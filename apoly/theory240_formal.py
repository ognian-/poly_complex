#!/usr/bin/env python3
"""Build and axiom audit for the selective Theory240 Lean kernel."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from theory240_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULE = "EnvLean/Theory240Core.lean"
MODULE_NAME = "EnvLean.Theory240Core"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
REQUIRED = {
    "EnvLean.Theory240Core.merge_kernel_form",
    "EnvLean.Theory240Core.merge_surjective_coordinates",
    "EnvLean.Theory240Core.collision_address_ranks",
    "EnvLean.Theory240Core.split_octic_collision_Milnor_rank",
    "EnvLean.Theory240Core.invariant_coinvariant_profile",
    "EnvLean.Theory240Core.anti_block_Gram_determinant_exponent",
    "EnvLean.Theory240Core.minus_one_band_total",
    "EnvLean.Theory240Core.selected_packet_is_proper",
    "EnvLean.Theory240Core.exceptional_intersection_profile",
    "EnvLean.Theory240Core.exceptional_relation_rank",
    "EnvLean.Theory240Core.finite_kernel_is_not_universal_Hodge",
    "EnvLean.Theory240Core.automatic_promotions",
    "EnvLean.Theory240Core.benchmark_hard_discharges",
}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def parse_axioms(output):
    pattern = re.compile(
        r"'(?P<name>EnvLean\.Theory240Core\.[^']+)' "
        r"(?:(?:depends on axioms: \[(?P<axioms>.*?)\])|"
        r"(?:does not depend on any axioms))",
        re.DOTALL,
    )
    rows = []
    for match in pattern.finditer(output):
        raw = match.group("axioms")
        axioms = [] if raw is None else [item.strip() for item in raw.split(",") if item.strip()]
        rows.append({"name": match.group("name"), "kind": "theorem", "axioms": axioms})
    return rows


def build(write=False):
    compiled = run(("../lean-env.sh", "lake", "build", MODULE_NAME))
    audited = run(("../lean-env.sh", "lake", "env", "lean", MODULE))
    version = run(("../lean-env.sh", "lean", "--version"))
    rows = parse_axioms(audited.stdout + "\n" + audited.stderr)
    names = {row["name"] for row in rows}
    unexpected = sorted({axiom for row in rows for axiom in row["axioms"] if axiom not in ALLOWED_AXIOMS})
    source_text = (LEAN_DIR / MODULE).read_text()
    receipt = seal({
        "schema": "Theory240-selective-Lean-build-receipt-v1",
        "module": MODULE_NAME,
        "build_returncode": compiled.returncode,
        "audit_returncode": audited.returncode,
        "lean_version": version.stdout.strip(),
        "source": {"path": f"env-lean/{MODULE}", "sha256": file_digest(LEAN_DIR / MODULE),
                   "contains_sorry": bool(re.search(r"\bsorry\b", source_text))},
        "theorem_count": len(rows),
        "unexpected_axioms": unexpected,
        "stderr_tail": (compiled.stderr + audited.stderr)[-3000:],
        "authority": "kernel-checked collision-coordinate and finite arithmetic only; no Chow, LMHS, Orlov, regulator, or Hodge-conjecture claim",
    })
    export = seal({
        "schema": "Theory240-Lean-declaration-export-v1",
        "receipt_digest": receipt["digest"],
        "declarations": rows,
        "theorem_names": sorted(names),
        "allowed_axioms": sorted(ALLOWED_AXIOMS),
        "unexpected_axioms": unexpected,
    })
    checks = {
        "selective_build_passes": compiled.returncode == 0,
        "direct_audit_passes": audited.returncode == 0,
        "required_theorems_audited": REQUIRED <= names,
        "exactly_thirteen_theorems": len(rows) == 13,
        "no_sorry": not receipt["source"]["contains_sorry"],
        "no_unexpected_axioms": not unexpected,
        "source_pinned": len(receipt["source"]["sha256"]) == 64,
        "authority_boundary_exported": "EnvLean.Theory240Core.finite_kernel_is_not_universal_Hodge" in names,
    }
    panel = finalize_panel({
        "schema": "Theory240-formal-panel-v1",
        "receipt_digest": receipt["digest"],
        "export_digest": export["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory240-lean-declarations.json", export)
        write_json(ROOT / "theory240-lean-computation-panel.json", panel)
    return panel, receipt, export


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, receipt, _ = build(args.write)
    print(json.dumps({"failures": panel["failures"], "theorems": receipt["theorem_count"],
                      "unexpected_axioms": receipt["unexpected_axioms"],
                      "lean_version": receipt["lean_version"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
