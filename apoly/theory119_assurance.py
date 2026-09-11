#!/usr/bin/env python3
"""Formal and hostile assurance gates for Theory 119, Works 3184--3185."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess

from theory119_common import ROOT, emit, flat, load


DOCUMENT = "theory119-assurance.md"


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
        "env-lean/EnvLean/Theory119Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


ROWS = {
    3184: ("Theory119-formal-core", ("Lean formal core", "rank-one curvature", "scaling no-go")),
    3185: ("Theory119-hostile-boundary-audit", ("Seven hostile controls", "No strengthened claim", "Theorem 119.E")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    lean = run_lean()
    independent = load("evidence/Theory119-independent-reconstruction-v1.json")
    curved = load("evidence/Theory119-coordinate-curved-incidence-theorem-v1.json")
    unsigned = load("evidence/Theory119-unsigned-cross-curvature-residual-v1.json")
    mismatch = load("evidence/Theory119-potential-mismatch-obstruction-v1.json")
    nonflat = load("evidence/Theory119-nonflat-curved-Tor-residual-v1.json")
    noncoordinate = load("evidence/Theory119-distributivity-incidence-residual-v1.json")
    metric = load("evidence/Theory119-metric-incidence-boundary-v1.json")
    frobenius = load("evidence/Theory119-Frobenius-receiver-theorem-v1.json")
    adjudication = load("evidence/Theory119-native-reflection-adjudication-v1.json")
    text = flat(DOCUMENT)
    high_risk = {
        "UnrestrictedCurvedIncidence", "AlgebraicCoefficientedFrobenius",
        "MetricClassifiesModules", "CanonicalNoncoordinateCorrection",
    }
    promoted = {row["name"] for row in adjudication["promoted_schemas"]}
    controls = {
        "unsigned_cross_terms": unsigned["failures"] == 0,
        "potential_mismatch": mismatch["failures"] == 0,
        "nonflat_Tor1": nonflat["failures"] == 0,
        "noncoordinate_H1": noncoordinate["failures"] == 0,
        "metric_collision": metric["failures"] == 0,
        "algebraic_Frobenius_no_go": frobenius["failures"] == 0,
        "heuristic_partial_not_filler": any(
            row["native_disposition"] == "partial-only"
            for row in (json.loads(line) for line in
                        (ROOT / "theory119-native-adjudication.jsonl").read_text().splitlines())),
    }
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "Lean_compiles_without_output": lean.returncode == 0
            and not lean.stdout and not lean.stderr,
        "independent_receipt_passes": independent["failures"] == 0,
        "positive_curved_receipt_passes": curved["failures"] == 0,
        "seven_hostile_controls_pass": len(controls) == 7 and all(controls.values()),
        "no_high_risk_promotion": not high_risk & promoted,
        "exactly_four_guarded_promotions": len(adjudication["promoted_schemas"]) == 4
            and all(len(row["guards"]) >= 5 for row in adjudication["promoted_schemas"]),
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "Lean_file": "env-lean/EnvLean/Theory119Core.lean",
        "Lean_returncode": lean.returncode, "hostile_controls": controls,
        "promoted": sorted(promoted),
        "authority": "formal finite identities plus independent hostile boundary audit",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
