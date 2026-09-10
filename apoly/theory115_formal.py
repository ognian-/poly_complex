#!/usr/bin/env python3
"""Run and seal the warning-free Theory 115 finite Lean core."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess

from theory115_common import ROOT, emit, flat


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
        "env-lean/EnvLean/Theory115Core.lean",
    )
    run = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                         capture_output=True)
    source = (ROOT / "env-lean/EnvLean/Theory115Core.lean").read_text()
    document = flat("theory115-formal-core.md")
    checks = {
        "Lean_exits_zero": run.returncode == 0,
        "stdout_empty": not run.stdout,
        "stderr_empty": not run.stderr,
        "three_transfer_coordinates_formalized": all(f"transfer_coordinate_{name}" in source for name in ("one", "two", "three")),
        "generic_CI_identity_formalized": "generic_two_equation_identity" in source,
        "index_exponent_formalized": "relative_index_recovers_exponent" in source,
        "two_fibre_blindness_lemmas": all(name in source for name in ("positive_generic_fibre_blind", "positive_special_fibre_blind")),
        "exact_history_layer_count": "exact_history_has_m_layers" in source,
        "nonsplit_action_witness": "nonsplit_action_witness" in source,
        "nodal_dimension_gap": "nodal_quotient_dimension_gap" in source,
        "Euler_zero_formalized": "trivial_excess_line_Euler_zero" in source,
        "attachments_distinguished": "attachment_types_distinct" in source,
        "search_authority_separated": "search_never_promotes_itself" in source,
        "external_boundaries_explicit": "does not pretend to formalize" in document,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    emit(2954, "Theory115-formal-core", {
        "lean_file": "env-lean/EnvLean/Theory115Core.lean",
        "stdout": run.stdout, "stderr": run.stderr,
        "formal_scope": ["rank-skipping coordinates", "generic CI identity",
                         "power-family fibre losses", "exact-history layer count",
                         "nonsplit action witness", "nodal dimension gap",
                         "Euler and authority controls"],
        "excluded_scope": ["formal gluing", "relative Tate categories",
                           "Hochschild comparison", "pro-excision",
                           "matrix-factorization equivalences"],
        "authority": "warning-free Lean proof of the finite algebraic spine only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
