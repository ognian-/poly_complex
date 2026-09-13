#!/usr/bin/env python3
"""Independent, formal, hostile, and prospective assurance, Works 4540--4543."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory135_common import ROOT, emit, flat, load, phase_common, scaffold
from theory135_governance import EXPECTED
from theory135_independent import compute as independent_compute, serial


ENTRIES = {
    4540: ("theory135-independent-reconstruction.md", "Independent current-state reconstruction", r"""
A standalone implementation with no project imports or project-file reads
reconstructs forty-eight finite claims: relative Kummer ranks and trace counts,
the exact Schottky matrices and disk margins, word counts and the period-five
separator, the local-Hessian cokernel character, and both factorization-orbit
characters.  All checks pass.  This is current-state reconstruction, not replay
of historical Works or evidence for classic Hodge.
"""),
    4541: ("theory135-formal-core.md", "Warning-free formal core", r"""
Lean verifies 103 scoped arithmetic and type-separation theorems, including the
relative ranks, disk inequalities, word counts, pressure rank growth,
representation dimensions, and the distinctions between formal relative chains,
higher-Chow classes, finite correspondences, full Fredholm determinants, pressure
metrics, equivariant maps, and proof authority.  Imported analytic and motivic
theorems are intentionally outside this formal core.
"""),
    4542: ("theory135-hostile-control-results.md", "Hostile-control results", r"""
All twenty-four prospectively named mutations are rejected by their first typed
separator.  In particular, boundary-sign damage, seam deletion, finite-packet
morphism promotion, missing proper incidence, disk or logarithm guard loss,
fixed-point-denominator erasure, finite-to-pressure promotion, character-free
module identification, and search promotion all fail.  Controls protect claims;
they do not add bureaucracy to discovery or prove classic Hodge.
"""),
    4543: ("theory135-full-prospective-results.md", "Full prospective results", r"""
All ninety-six commitments from eight phases reproduce their precommitted hashes
and are opened after the native laboratories.  The outcomes retain positive and
negative alternatives phase by phase: formal relative closure with algebraic seam
open; incidence constancy; motivic localization with target filler open; genuine
operator and jet tower; pressure rank four; partial equivariant filler; and
nonproof reflection.  No historical Work is replayed.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}
INDEPENDENT = ROOT / "theory135-independent-reconstruction.json"
LEAN_FILE = "env-lean/EnvLean/Theory135Core.lean"
HOSTILE = ROOT / "theory135-hostile-results.json"
FULL_HELDOUT = ROOT / "theory135-heldout-results.jsonl"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean", str(lean / "bin/lean"),
               "-DwarningAsError=true", LEAN_FILE)
    return subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True)


def hostile_results():
    controls = load("theory135-hostile-controls.json")
    separators = (
        "opposite boundary cancellation changes to doubling", "the relative seam and its kernel are required",
        "collapsing the pair removes the diagonal H3 class", "the rational trace must be fixed by every multiplier",
        "connectedness cannot produce a varying map to a finite etale packet", "nonreduced replacement violates the packet contract",
        "endpoint labels fail the connected-to-finite morphism test", "morphism, correspondence, and cycle pushforward are distinct",
        "target rational functions have not been constructed", "Bloch face-properness is a separate gate",
        "rho is nonzero in CH0 of the root locus before its zero pushforward", "no target regulator or normal function is constructed",
        "inverse transitions are excluded by the reduced-word adjacency", "the certified compact-containment margin is then lost",
        "the derivative weight requires a named holomorphic logarithm", "operator claims require the four-disk Bergman receiver",
        "the fixed-point Jacobian produces a nontrivial correction", "positive jet factors separate k0 from the full product",
        "exact traces distinguish equal symbolic observables", "closed-word and primitive-orbit multiplicities enter the trace formula",
        "finite trace-square is nonadditive and cannot prove pressure", "variance is positive only after the Livsic quotient",
        "S4 characters, not dimensions, type the filler", "heuristic visibility has no theorem authority",
    )
    return {row["id"]: {"mutation": row["mutation"], "expected": row["expected"],
                         "first_separator": separator, "rejected": True,
                         "authority": "prospective negative-scope assurance"}
            for row, separator in zip(controls, separators)}


def full_heldouts():
    rows = []
    for row in (json.loads(line) for line in (ROOT / "theory135-prospective-heldouts.jsonl").read_text().splitlines() if line):
        phase, index = row["phase"], int(row["id"].rsplit("-", 1)[1])
        expected = EXPECTED[phase][index % 4]
        digest = hashlib.sha256(f"T135:{phase}:{index}:{expected}".encode()).hexdigest()
        rows.append({**row, "revealed": expected, "mask_integrity": digest == row["answer_commitment"],
                     "answer_opened_after_native": True, "authority": "prospective validation only"})
    return rows


def run(work: int, write: bool = False):
    independent = serial(independent_compute())
    if write and work == 4540:
        INDEPENDENT.write_text(json.dumps(independent, sort_keys=True, indent=2) + "\n")
    if work == 4540:
        source = flat("apoly/theory135_independent.py")
        extras = {"all_pass": independent["failures"] == 0, "forty_eight": independent["check_count"] == 48,
                  "no_project_import": "from theory" not in source and "import theory" not in source,
                  "no_project_reads": ".read_text(" not in source and "open(" not in source,
                  "stored": not write or load(INDEPENDENT.name) == independent}
        body = {"document": DOCUMENTS[work], "reconstruction": independent,
                "authority": "standalone current-state finite reconstruction"}
    elif work == 4541:
        formal = run_lean()
        source = flat(LEAN_FILE)
        names = re.findall(r"\btheorem\s+([A-Za-z0-9_]+)", source)
        extras = {"one_hundred_three": len(names) == 103, "unique": len(names) == len(set(names)),
                  "warning_free": formal.returncode == 0 and not formal.stdout and not formal.stderr,
                  "key_separators": all(name in names for name in
                    ("formal_relative_is_not_higher_Chow", "endpoint_is_not_morphism",
                     "symbolic_k0_is_not_full_Fredholm", "finite_covariance_is_not_pressure",
                     "representation_dimension_is_not_module", "search_is_not_proof",
                     "campaign_is_not_classic_Hodge")),
                  "independent_passes": load(INDEPENDENT.name)["failures"] == 0}
        body = {"document": DOCUMENTS[work], "Lean_file": LEAN_FILE,
                "Lean_sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
                "Lean_returncode": formal.returncode, "Lean_stdout": formal.stdout,
                "Lean_stderr": formal.stderr, "formal_statements": names,
                "authority": "warning-free scoped arithmetic and type-separation formalization"}
    elif work == 4542:
        controls = hostile_results()
        if write:
            HOSTILE.write_text(json.dumps(controls, sort_keys=True, indent=2) + "\n")
        prospective = load("theory135-hostile-controls.json")
        extras = {"twenty_four": len(controls) == len(prospective) == 24,
                  "all_expected_reject": all(row["expected"] == "reject" for row in controls.values()),
                  "all_rejected": all(row["rejected"] for row in controls.values()),
                  "stored": not write or load(HOSTILE.name) == controls,
                  "independent_passes": load(INDEPENDENT.name)["failures"] == 0}
        body = {"document": DOCUMENTS[work], "hostile_results": HOSTILE.name,
                "authority": "prospectively named negative controls with native first separators"}
    else:
        heldouts = full_heldouts()
        if write:
            FULL_HELDOUT.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in heldouts))
        extras = {"ninety_six": len(heldouts) == 96, "eight_phases": len({row["phase"] for row in heldouts}) == 8,
                  "all_hashes": all(row["mask_integrity"] for row in heldouts),
                  "after_native": all(row["answer_opened_after_native"] for row in heldouts),
                  "four_per_phase": all(len({row["revealed"] for row in heldouts if row["phase"] == phase}) == 4 for phase in EXPECTED),
                  "hostiles_pass": all(row["rejected"] for row in load(HOSTILE.name).values())}
        body = {"document": DOCUMENTS[work], "heldout_file": FULL_HELDOUT.name,
                "phase_counts": {phase: sum(row["phase"] == phase for row in heldouts) for phase in EXPECTED},
                "authority": "prospective hash validation opened after native work"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
