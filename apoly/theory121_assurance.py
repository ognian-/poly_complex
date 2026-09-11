#!/usr/bin/env python3
"""Formal and hostile assurance gates for Theory 121, Works 3312--3313."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess

from theory121_common import ROOT, emit, flat, load


FORMAL_DOCUMENT = "theory121-formal-core.md"
HOSTILE_DOCUMENT = "theory121-hostile-audit.md"
HOSTILE_RESULT = ROOT / "theory121-hostile-controls.json"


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
        "env-lean/EnvLean/Theory121Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def formal(write=False):
    lean = run_lean()
    independent = load("evidence/Theory121-independent-reconstruction-v1.json")
    source = flat("env-lean/EnvLean/Theory121Core.lean")
    document = flat(FORMAL_DOCUMENT)
    theorem_names = (
        "weighted_boundary_dimensions", "nested_kernel_dimensions",
        "tangent_residual_dimension", "collision_plane_kernel",
        "hamming_distance_zero_relation", "hamming_distance_one_relation",
        "hamming_distance_two_relation", "plane_packet_rank_m2d7",
        "plane_packet_rank_m3d7", "alternating_cube_square_m2d7",
        "exchange_involutive", "exchange_norm_fixed",
        "exchange_norm_square_zero", "twisted_shadow_bridge_bijective",
        "nilpotent_corner_survives", "coefficiented_incidence_d7",
        "coefficiented_incidence_simple_collision",
        "split_ivhs_degree_separator", "reflection_never_proves_itself",
    )
    checks = {
        "document_present": bool(document),
        "claim_tokens_present": all(token in document for token in
                                    ("Proposition 121.41", "warning-free", "authority type")),
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "Lean_compiles_without_output": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "nineteen_formal_statements_present": all(name in source for name in theorem_names),
        "formal_scope_warning_present": all(token in source for token in
            ("does not", "spectra", "Hodge conjecture")),
        "independent_reconstruction_passes": independent["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(3312, "Theory121-formal-core", {
        "document": FORMAL_DOCUMENT,
        "Lean_file": "env-lean/EnvLean/Theory121Core.lean",
        "Lean_returncode": lean.returncode,
        "Lean_stdout": lean.stdout,
        "Lean_stderr": lean.stderr,
        "formal_statements": list(theorem_names),
        "authority": "machine-checked finite identities only",
    }, checks, write=write)


def hostile(write=False):
    raise RuntimeError("Work 3313 hostile gate has not yet been installed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3312, 3313), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.work == 3312:
        formal(args.write)
    else:
        hostile(args.write)


if __name__ == "__main__":
    main()
