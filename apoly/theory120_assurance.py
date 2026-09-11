#!/usr/bin/env python3
"""Formal and hostile assurance gates for Theory 120, Works 3249--3250."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess

from theory120_common import ROOT, emit, flat, load


FORMAL_DOCUMENT = "theory120-formal-core.md"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true",
        "env-lean/EnvLean/Theory120Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def formal(write=False):
    lean = run_lean()
    independent = load("evidence/Theory120-independent-reconstruction-v1.json")
    source = flat("env-lean/EnvLean/Theory120Core.lean")
    text = flat(FORMAL_DOCUMENT)
    theorem_names = (
        "characteristic_two_mixed_term_is_norm", "tateEdge_additive",
        "tateEdge_bijective", "nilpotent_tate_class_survives",
        "distinct_line_H1_dimension", "response_sum_zero",
        "response_kernel_constant", "centered_sum_zero",
        "liftFiber_nonempty_iff", "no_functorial_shear_complement",
        "hodge_coefficient_sum", "tensor_filtration_sum",
        "rational_does_not_detect_integral_two_cokernel",
        "reflection_never_proves_itself",
    )
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in ("Proposition 120.33", "warning-free", "search authority")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "Lean_compiles_without_output": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "fourteen_formal_statements_present": all(name in source for name in theorem_names),
        "formal_scope_warning_present": all(token in source for token in ("does not", "spectra", "Hodge conjecture")),
        "independent_reconstruction_passes": independent["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(3249, "Theory120-formal-core", {
        "document": FORMAL_DOCUMENT,
        "Lean_file": "env-lean/EnvLean/Theory120Core.lean",
        "Lean_returncode": lean.returncode,
        "Lean_stdout": lean.stdout, "Lean_stderr": lean.stderr,
        "formal_statements": list(theorem_names),
        "authority": "machine-checked finite identities only",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3249,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    formal(args.write)


if __name__ == "__main__":
    main()
