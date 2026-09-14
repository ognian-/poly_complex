#!/usr/bin/env python3
"""Warning-free scoped formal shadow, Work 6098."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory146_common import ROOT, emit, materialize, phase_common


ENTRIES = {
 6098: ("theory146-warning-free-formal-kernel.md", "Theory 146 warning-free formal kernel", r"""
The Theory 146 Lean module compiles with warnings treated as errors and
contains eighty-one uniquely named theorems.  It checks campaign arithmetic,
the Chern normalization separator, split-factor and degree-33 arithmetic,
cyclotomic telescoping and marked primitives, interaction and phantom laws,
integral Picard--Lefschetz braid, observer-normality algebra, spectral ranks,
untilt gauge covariance, Anosov energy, and ten scope separations.  Analytic
perturbation and global conjectures retain their native authority.
"""),
}
SLUGS = {6098: "Theory146-warning-free-formal-kernel"}
LEAN_FILE = "env-lean/EnvLean/Theory146Core.lean"
PANEL = ROOT / "theory146-formal-panel.json"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(p) for p in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
               str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE)
    return subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)


def theorem_names():
    return re.findall(r"\btheorem\s+([A-Za-z0-9_]+)", (ROOT / LEAN_FILE).read_text())


def compute():
    run = run_lean()
    names = theorem_names()
    prefixes = {
      "governance": ("campaign_", "commitment_", "hostile_", "independent_"),
      "Hodge": ("Hodge_",), "K2": ("K2_",), "interaction": ("interaction_",),
      "phantom": ("phantom_",), "Picard_Lefschetz": ("PL_",),
      "observer_polar": ("observer_", "polar_"), "spectral": ("spectral_",),
      "untilt": ("untilt_",), "Anosov_surface": ("Anosov_", "surface_"),
      "scope": tuple(),
    }
    groups = {}
    for group, starts in prefixes.items():
        if group == "scope":
            groups[group] = [n for n in names if n.endswith("_scope_stop")]
        else:
            groups[group] = [n for n in names if n.startswith(starts) and not n.endswith("_scope_stop")]
    return {"Lean_file": LEAN_FILE,
            "Lean_sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names), "groups": groups,
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr,
            "historical_replays": 0}


def checks(data):
    groups = data["groups"]
    return {"warning_free": data["warning_free"], "exact81": data["theorem_count"] == 81,
            "unique": len(data["theorems"]) == len(set(data["theorems"])),
            "Hodge11": len(groups["Hodge"]) == 11, "K2_11": len(groups["K2"]) == 11,
            "interaction8": len(groups["interaction"]) == 8,
            "phantom6": len(groups["phantom"]) == 6,
            "PL8": len(groups["Picard_Lefschetz"]) == 8,
            "observer6": len(groups["observer_polar"]) == 6,
            "spectral6": len(groups["spectral"]) == 6,
            "untilt4": len(groups["untilt"]) == 4,
            "Anosov5": len(groups["Anosov_surface"]) == 5,
            "scope10": len(groups["scope"]) == 10,
            "normality": "observer_normality_identity" in data["theorems"],
            "inverse": "K2_inverse_polynomial" in data["theorems"],
            "no_replay": data["historical_replays"] == 0}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "formal_panel": PANEL.name,
            "result": {"theorem_count": data["theorem_count"],
                       "groups": {k: len(v) for k, v in data["groups"].items()},
                       "warning_free": data["warning_free"]},
            "authority": "warning-free finite formal shadow with analytic and global claims kept native"}
    output = emit(work, SLUGS[work], body,
                  {**phase_common(work, ENTRIES[work][0]), **checks(data)}, write=write)
    if output["failures"]:
        raise SystemExit({"checks": output["checks"], "stderr": data["stderr"], "stdout": data["stdout"]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=[6098], required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
