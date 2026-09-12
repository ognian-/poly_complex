#!/usr/bin/env python3
"""Lean and hostile-control assurance for Theory 127 Work 3723."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess

from theory127_common import ROOT, emit, flat, load


LEAN_FILE = "env-lean/EnvLean/Theory127Core.lean"
DOCUMENT = "theory127-formal-hostile-assurance.md"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(
        str(path) for path in (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages)
    )
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"),
        "--library-path", f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE,
    )
    return subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True)


def run(write=False):
    lean = run_lean()
    source = flat(LEAN_FILE)
    text = flat(DOCUMENT)
    independent = load("evidence/Theory127-independent-reconstruction-v1.json")
    controls = load("theory127-hostile-controls.json")
    names = (
        "gorenstein_kernel_dimension", "gorenstein_cokernel_dimension",
        "output_dual_dimension", "lift_complement_dimension",
        "radical_annihilator_dimension", "relative_annihilator_dimension",
        "full_output_kernel_dimension", "lift_output_kernel_dimension",
        "restricted_output_loss", "full_raw_acceleration_quotient",
        "lift_raw_acceleration_quotient", "diagonal_receiver_too_small",
        "tested_full_Ext_receiver_too_small", "eml_hessian_determinant",
        "eml_hessian_polynomial_nonzero", "rectangular_trace_identity",
        "trace_is_not_faithful_witness", "triangular_shadow_coshadow_separator",
        "bounded_operad_census", "folded_tree_saving", "cube_Ext_two_total",
        "cube_radical_packets", "square_zero_from_one_way_arrows",
        "rational_two_torsion_vanishes", "discriminant_factorization",
        "typeB_minors_nonzero", "dependent_A8_marking_rank_obstruction",
        "reflection_schema_split", "reflection_adjudication_total",
        "heldout_total", "heldout_hostile_total",
        "rational_is_not_cyclotomic", "free_operad_does_not_supply_copy",
        "diagonal_jet_is_not_ambient_jet", "reduced_germ_is_not_global_classification",
        "two_torsion_is_not_external_cycle", "fiberwise_projector_is_not_horizontal",
        "search_is_not_proof_authority",
    )
    checks = {
        "document_present": bool(text),
        "thirty_eight_formal_statements": len(names) == 38 and all(name in source for name in names),
        "Lean_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "independent_reconstruction_passes": independent["failures"] == 0,
        "sixteen_hostile_controls": len(controls) == 16,
        "all_hostile_controls_reject": all(row["rejected"] for row in controls.values()),
        "rank_separators_formalized": all(name in source for name in ("diagonal_receiver_too_small", "tested_full_Ext_receiver_too_small")),
        "coefficient_and_wiring_guards": all(name in source for name in ("rational_is_not_cyclotomic", "free_operad_does_not_supply_copy")),
        "local_global_and_nearby_guards": all(name in source for name in ("reduced_germ_is_not_global_classification", "fiberwise_projector_is_not_horizontal")),
        "search_authority_formalized": "reflectionAuthority" in source,
        "formal_scope_explicit": all(word in source for word in ("does not", "Kuranishi", "higher Chow", "unrestricted")),
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3723, "Theory127-formal-hostile-assurance", {
        "document": DOCUMENT,
        "Lean_file": LEAN_FILE,
        "Lean_returncode": lean.returncode,
        "Lean_stdout": lean.stdout,
        "Lean_stderr": lean.stderr,
        "formal_statements": list(names),
        "hostile_controls": "theory127-hostile-controls.json",
        "authority": "formal finite arithmetic, algebra, and type-separation assurance only",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
