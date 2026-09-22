#!/usr/bin/env python3
"""Build and axiom audit for the selective Theory239 Lean kernel."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from theory239_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULE = "EnvLean/Theory239Core.lean"
MODULE_NAME = "EnvLean.Theory239Core"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
REQUIRED = {
    "EnvLean.Theory239Core.augmentation_fixed_vector_zero",
    "EnvLean.Theory239Core.split_octic_determinant_exponent",
    "EnvLean.Theory239Core.plane_wall_codimension",
    "EnvLean.Theory239Core.blowup_line_in_P3_rank_profile",
    "EnvLean.Theory239Core.quantum_residue_constant_gap",
    "EnvLean.Theory239Core.cubic_residue_discriminant",
    "EnvLean.Theory239Core.curve_residue_discriminant",
    "EnvLean.Theory239Core.numeric_kernel_is_not_universal_Hodge",
    "EnvLean.Theory239Core.automatic_promotions",
    "EnvLean.Theory239Core.benchmark_hard_discharges",
}


def run(command):
    return subprocess.run(
        command, cwd=LEAN_DIR, text=True, capture_output=True,
        check=False, timeout=1800,
    )


def parse_axioms(output):
    pattern = re.compile(
        r"'(?P<name>EnvLean\.Theory239Core\.[^']+)' "
        r"(?:(?:depends on axioms: \[(?P<axioms>.*?)\])|"
        r"(?:does not depend on any axioms))",
        re.DOTALL,
    )
    declarations = []
    for match in pattern.finditer(output):
        raw = match.group("axioms")
        axioms = [] if raw is None else [item.strip() for item in raw.split(",") if item.strip()]
        declarations.append({
            "name": match.group("name"), "kind": "theorem", "axioms": axioms,
        })
    return declarations


def build(write=False):
    compiled = run(("../lean-env.sh", "lake", "build", MODULE_NAME))
    audited = run(("../lean-env.sh", "lake", "env", "lean", MODULE))
    version = run(("../lean-env.sh", "lean", "--version"))
    audit_output = audited.stdout + "\n" + audited.stderr
    declarations = parse_axioms(audit_output)
    names = {row["name"] for row in declarations}
    unexpected = sorted({
        axiom for row in declarations for axiom in row["axioms"]
        if axiom not in ALLOWED_AXIOMS
    })
    source_text = (LEAN_DIR / MODULE).read_text()
    receipt = seal({
        "schema": "Theory239-selective-Lean-build-receipt-v1",
        "module": MODULE_NAME,
        "build_returncode": compiled.returncode,
        "audit_returncode": audited.returncode,
        "lean_version": version.stdout.strip(),
        "source": {
            "path": f"env-lean/{MODULE}",
            "sha256": file_digest(LEAN_DIR / MODULE),
            "contains_sorry": bool(re.search(r"\bsorry\b", source_text)),
        },
        "theorem_count": len(declarations),
        "unexpected_axioms": unexpected,
        "stderr_tail": (compiled.stderr + audited.stderr)[-3000:],
        "authority": (
            "kernel-checked finite arithmetic and an integral augmentation-lattice "
            "fixed-vector lemma only; geometric dimension inputs, blow-up comparison, "
            "source theorems, and universal Hodge claims remain outside this authority"
        ),
    })
    export = seal({
        "schema": "Theory239-Lean-declaration-export-v1",
        "receipt_digest": receipt["digest"],
        "declarations": declarations,
        "theorem_names": sorted(names),
        "allowed_axioms": sorted(ALLOWED_AXIOMS),
        "unexpected_axioms": unexpected,
    })
    checks = {
        "selective_build_passes": compiled.returncode == 0,
        "direct_audit_passes": audited.returncode == 0,
        "required_theorems_audited": REQUIRED <= names,
        "exactly_ten_audited_theorems": len(declarations) == 10,
        "no_sorry": not receipt["source"]["contains_sorry"],
        "no_unexpected_axioms": not unexpected,
        "source_pinned": len(receipt["source"]["sha256"]) == 64,
        "authority_boundary_exported": (
            "EnvLean.Theory239Core.numeric_kernel_is_not_universal_Hodge" in names
        ),
    }
    panel = finalize_panel({
        "schema": "Theory239-formal-computation-panel-v1",
        "receipt_digest": receipt["digest"],
        "export_digest": export["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory239-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory239-lean-declarations.json", export)
        write_json(ROOT / "theory239-lean-computation-panel.json", panel)
    return panel, receipt, export


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, receipt, _ = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "theorems": receipt["theorem_count"],
        "unexpected_axioms": receipt["unexpected_axioms"],
        "lean_version": receipt["lean_version"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
