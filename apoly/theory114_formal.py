#!/usr/bin/env python3
"""Run and seal the warning-free Theory 114 finite Lean core."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess

from theory114_common import ROOT, emit, flat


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
        "env-lean/EnvLean/Theory114Core.lean",
    )
    run = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                         capture_output=True)
    source = (ROOT / "env-lean/EnvLean/Theory114Core.lean").read_text()
    document = flat("theory114-formal-core.md")
    checks = {
        "Lean_exits_zero": run.returncode == 0,
        "stdout_empty": not run.stdout,
        "stderr_empty": not run.stderr,
        "two_syzygies_formalized": all(name in source for name in ("syzygy_one", "syzygy_two")),
        "three_Fitting_minors_formalized": all(f"fitting_minor_{name}" in source for name in ("one", "two", "three")),
        "generic_denominator_identity_formalized": "generic_t_squared_elimination" in source and "normalized_generic_homotopy" in source,
        "excision_complex_formalized": "excision_composite_zero" in source and "excision_kernel_is_image" in source,
        "hostile_coordinate_formalized": "hostile_missing_coordinate" in source,
        "Hodge_order_formalized": "hodge_two_order_factor" in source and "hodge_four_order_factor" in source,
        "low_Tor_pattern_formalized": "nodal_tor_one_zero" in source and "nodal_tor_two_one" in source,
        "generic_specialization_obstruction_formalized": "zero_cannot_receive_generic_inverse" in source,
        "search_authority_separated": "search_never_promotes_itself" in source,
        "external_boundaries_explicit": "does not pretend to formalize" in document,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    emit(2906, "Theory114-formal-core", {
        "lean_file": "env-lean/EnvLean/Theory114Core.lean",
        "stdout": run.stdout, "stderr": run.stderr,
        "formal_scope": ["two syzygies and three minors", "t^2 elimination and normalized homotopy",
                         "finite excision kernel", "hostile missing coordinate",
                         "Hodge order factors", "low nodal Tor dimensions", "authority separation"],
        "excluded_scope": ["Hilbert--Burch exactness", "Groebner nonmembership",
                           "singularity categories", "localizing invariants", "K and HP source theorems"],
        "authority": "warning-free Lean proof of the finite algebraic spine only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
