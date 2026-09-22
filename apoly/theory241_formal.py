#!/usr/bin/env python3
"""Build and axiom audit for the selective Theory 241 Lean kernel."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from theory241_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR = ROOT / "env-lean"
MODULE = "EnvLean/Theory241Core.lean"
MODULE_NAME = "EnvLean.Theory241Core"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
REQUIRED = {
    "EnvLean.Theory241Core.pair_plane_incidence_arithmetic",
    "EnvLean.Theory241Core.plane_difference_intersection",
    "EnvLean.Theory241Core.anti_plane_IVHS_convolution",
    "EnvLean.Theory241Core.tangent_excess_is_three",
    "EnvLean.Theory241Core.Smith_profile_rank",
    "EnvLean.Theory241Core.Smith_determinant_exponent",
    "EnvLean.Theory241Core.Walker_Euler_coefficient",
    "EnvLean.Theory241Core.transverse_Walker_rank",
    "EnvLean.Theory241Core.selected_packet_is_not_arbitrary_input",
    "EnvLean.Theory241Core.componentwise_return_is_not_arbitrary_input",
    "EnvLean.Theory241Core.automatic_promotions",
    "EnvLean.Theory241Core.benchmark_hard_discharges",
}


def run(command):
    return subprocess.run(command, cwd=LEAN_DIR, text=True, capture_output=True,
                          check=False, timeout=1800)


def parse_axioms(output):
    pattern = re.compile(
        r"'(?P<name>EnvLean\.Theory241Core\.[^']+)' "
        r"(?:(?:depends on axioms: \[(?P<axioms>.*?)\])|(?:does not depend on any axioms))",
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
    unexpected = sorted({a for row in rows for a in row["axioms"] if a not in ALLOWED_AXIOMS})
    text = (LEAN_DIR / MODULE).read_text()
    receipt = seal({
        "schema": "Theory241-selective-Lean-build-receipt-v1", "module": MODULE_NAME,
        "build_returncode": compiled.returncode, "audit_returncode": audited.returncode,
        "lean_version": version.stdout.strip(),
        "source": {"path": f"env-lean/{MODULE}", "sha256": file_digest(LEAN_DIR / MODULE),
                   "contains_sorry": bool(re.search(r"\bsorry\b", text))},
        "theorem_count": len(rows), "unexpected_axioms": unexpected,
        "stderr_tail": (compiled.stderr + audited.stderr)[-3000:],
        "authority": "kernel-checked finite arithmetic and authority separation only; no localization, Chow, Hodge-locus, categorical, or universal Hodge theorem",
    })
    export = seal({"schema": "Theory241-Lean-declaration-export-v1", "receipt_digest": receipt["digest"],
                   "declarations": rows, "theorem_names": sorted(names),
                   "allowed_axioms": sorted(ALLOWED_AXIOMS), "unexpected_axioms": unexpected})
    checks = {
        "build_passes": compiled.returncode == 0,
        "audit_passes": audited.returncode == 0,
        "required_audited": REQUIRED <= names,
        "twelve_theorems": len(rows) == 12,
        "no_sorry": not receipt["source"]["contains_sorry"],
        "no_unexpected_axioms": not unexpected,
        "source_pinned": len(receipt["source"]["sha256"]) == 64,
        "authority_boundary": "EnvLean.Theory241Core.selected_packet_is_not_arbitrary_input" in names,
    }
    panel = finalize_panel({"schema": "Theory241-formal-panel-v1",
                            "receipt_digest": receipt["digest"], "export_digest": export["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-lean-build-receipt.json", receipt)
        write_json(ROOT / "theory241-lean-declarations.json", export)
        write_json(ROOT / "theory241-lean-computation-panel.json", panel)
        (ROOT / "theory241-formal.md").write_text(
            "# Theory 241 selective formal kernel\n\nLean checks twelve stable arithmetic and authority "
            "theorems. The analytic, Chow, categorical, and universal-Hodge statements remain explicitly "
            "outside the kernel's authority.\n")
    return panel, receipt, export


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); panel,receipt,_=build(args.write)
    print(json.dumps({"failures":panel["failures"],"theorems":receipt["theorem_count"],
                      "unexpected_axioms":receipt["unexpected_axioms"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
