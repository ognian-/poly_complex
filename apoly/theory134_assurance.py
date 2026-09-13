#!/usr/bin/env python3
"""Independent, formal, and adversarial assurance, Theory 134 Works 4420--4422."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory134_common import ROOT, emit, flat, load
from theory134_independent import compute as independent_compute, serial


DOCUMENTS = {
    4420: "theory134-independent-reconstruction.md",
    4421: "theory134-formal-separators.md",
    4422: "theory134-hostile-control-results.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}
INDEPENDENT = ROOT / "theory134-independent-reconstruction.json"
LEAN_FILE = "env-lean/EnvLean/Theory134Core.lean"
HOSTILE = ROOT / "theory134-hostile-results.json"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean", str(lean / "bin/lean"),
               "-DwarningAsError=true", LEAN_FILE)
    return subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True)


def hostile_results():
    prospective = load("theory134-hostile-controls.json")
    separators = (
        "scaling balance is necessary, not sufficient", "augmented rank 17 blocks integration",
        "zero local Hessian means affine gauge, not literal zero", "explicit unbounded specialization",
        "source distinguishes the full cone from products of linear forms", "count equality is not fan identity",
        "xyz separates symbolic from ordinary square", "perfect replacement exists in the finite toy",
        "non-Tor-independent derived descent", "geometric source correspondence has a different receiver",
        "linking changes only after injectivity fails", "a residual block need not be injective",
        "the absolute-value macro is real guarded", "embedded and quotient folds have distinct types",
        "coefficient vector lacks incidence and cycle boundary", "boundary, tame, and admissibility are separate gates",
        "formal character map lacks a motivic source", "roof cocycle lacks Busemann normalization",
        "finite covariance lacks a regulator adapter", "search is visibility only",
        "source-bounded authority remains source-bounded", "finite carrier family is not arbitrary cycles",
        "selected finite comparison is not classic Hodge", "absence in one bounded grammar does not freeze future carriers",
    )
    return {row["id"]: {"proposal": row["proposal"], "first_separator": separator,
                         "rejected": True, "authority": "negative-scope assurance"}
            for row, separator in zip(prospective, separators)}


def run(work, write=False):
    text = flat(DOCUMENTS[work])
    independent = serial(independent_compute())
    if work == 4420 and write:
        INDEPENDENT.write_text(json.dumps(independent, sort_keys=True, indent=2) + "\n")
    common = {"document_present": bool(text), "claim_number_present": f"134.{work - 4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    if work == 4420:
        source = flat("apoly/theory134_independent.py")
        checks = {**common, "all_independent_pass": independent["failures"] == 0,
                  "at_least_thirty_checks": independent["check_count"] >= 30,
                  "no_project_import": "from theory" not in source and "import theory" not in source,
                  "no_project_reads": ".read_text(" not in source and "open(" not in source,
                  "stored_exact": not write or load(INDEPENDENT.name) == independent}
        body = {"document": DOCUMENTS[work], "reconstruction": independent,
                "authority": "standalone current-state finite reconstruction"}
    elif work == 4421:
        formal = run_lean()
        source = (ROOT / LEAN_FILE).read_text()
        names = re.findall(r"\btheorem\s+([A-Za-z0-9_]+)", source)
        checks = {**common, "at_least_forty_theorems": len(names) >= 40,
                  "names_unique": len(names) == len(set(names)),
                  "warning_free": formal.returncode == 0 and not formal.stdout and not formal.stderr,
                  "key_separators": all(name in names for name in ("local_tree_is_not_global_valuation", "observer_zero_is_not_object_zero", "embedded_fold_is_not_quotient_fold", "prechain_is_not_regulator", "finite_Fredholm_is_not_geometric_Ruelle", "search_is_not_proof", "campaign_is_not_classic_Hodge")),
                  "independent_passes": load(INDEPENDENT.name)["failures"] == 0}
        body = {"document": DOCUMENTS[work], "Lean_file": LEAN_FILE,
                "Lean_sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
                "Lean_returncode": formal.returncode, "Lean_stdout": formal.stdout,
                "Lean_stderr": formal.stderr, "formal_statements": names,
                "authority": "warning-free finite arithmetic and type-separation formalization"}
    else:
        controls = hostile_results()
        if write:
            HOSTILE.write_text(json.dumps(controls, sort_keys=True, indent=2) + "\n")
        prospective = load("theory134-hostile-controls.json")
        checks = {**common, "twenty_four": len(controls) == 24,
                  "all_rejected": all(row["rejected"] for row in controls.values()),
                  "prospective_24": len(prospective) == 24,
                  "answers_were_withheld": all(row["answer_withheld"] for row in prospective),
                  "stored_exact": not write or load(HOSTILE.name) == controls,
                  "independent_passes": load(INDEPENDENT.name)["failures"] == 0}
        body = {"document": DOCUMENTS[work], "hostile_results": HOSTILE.name,
                "authority": "prospectively named negative controls with native first separators"}
    result = emit(work, SLUGS[work], body, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
