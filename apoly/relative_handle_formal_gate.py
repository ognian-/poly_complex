#!/usr/bin/env python3
"""Work 2463: warning-free Lean gate for the stable closure spine."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
MODULE = "env-lean/EnvLean/RelativeHandleGITStabilization.lean"
ARCHIVE = "evidence/Relative-handle-GIT-stabilization-formal-gate-v1.json"


def build(write=False):
    text = (ROOT / MODULE).read_text()
    aggregate = json.loads((ROOT / "evidence/Relative-handle-GIT-stabilization-theorem-v1.json").read_text())
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(p) for p in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    cmd = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
           f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
           str(lean / "bin/lean"), "-DwarningAsError=true", MODULE)
    run = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    output = run.stdout + run.stderr
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", text, re.MULTILINE))
    required = (
        "sign_boundary_injective", "sl2_handle_formula",
        "occurrence_difference_is_kernel", "scalar_slice_identity",
        "ga_free_off_divisor", "fitting_good_gives_slice",
        "response_additive", "degree_two_dies_mod_two",
        "eml_base_jet_surjective", "visibility_is_not_authority",
    )
    checks = {
        "aggregate_theorem_passes": aggregate["failures"] == 0,
        "Lean_compiles_warning_free": run.returncode == 0 and not output.strip(),
        "at_least_twenty_theorems": len(names) >= 20,
        "all_required_theorems": all(name in names for name in required),
        "no_unfinished_placeholder": not re.search(r"\b(sorry|admit|axiom)\b", text),
        "holonomy_boundary_formalized": "sl2_handle_formula" in names,
        "occurrence_fold_formalized": "occurrence_fold_surjective" in names,
        "scalar_Ga_slice_formalized": "ga_free_off_divisor" in names,
        "add_one_response_formalized": "response_additive" in names,
        "coefficient_jump_control_formalized": "degree_two_dies_mod_two" in names,
        "search_authority_separation_formalized": "visibility_is_not_authority" in names,
        "scope_comment_excludes_global_claims": "remain outside" in text,
    }
    return emit_artifact(
        "Coh_poly/work2463-relative-handle-GIT-stabilization-formal-gate/v1",
        ARCHIVE,
        {"work": 2463, "module": MODULE, "theorem_names": names,
         "theorem_count": len(names), "compiler_output": output,
         "excluded": ("all-size strategy enumeration", "general relative GIT",
                      "general condensed comparison", "statistical limit theory"),
         "authority": "warning-free Lean algebraic spine"},
        checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
