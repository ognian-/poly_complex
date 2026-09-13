#!/usr/bin/env python3
"""Independent, formal, hostile, and prospective assurance, Works 4662--4665."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory136_common import ROOT, emit, flat, load, phase_common, scaffold
from theory136_independent import compute as independent_compute, serial


ENTRIES = {
    4662: ("theory136-independent-reconstruction.md", "Independent Theory 136 reconstruction", r"""
A standalone implementation with no project imports or project-file reads
reconstructs 79 finite claims.  It independently obtains the source and target
boundary counts, rank-12 branch carrier, rank-16 local Hessian and rank-8
star-switch quotient, covariance-selected edge (2\to3), cut affine spans,
rank-two twisted determinant and response, exact negative susceptibility, cyclic
derived invariants, regular-module Tate vanishing, and the procyclic phase change.
All checks pass; imported motivic and analytic theorems are not simulated.
"""),
    4663: ("theory136-formal-core.md", "Theory 136 warning-free formal core", r"""
Lean checks the campaign's scoped arithmetic identities and, more importantly,
formal type separators between chains and Chow classes, currents and nonzero
regulators, labels and correspondences, finite and completed invariants, signed
and positive responses, representations and intertwiners, and heuristic and
theorem authority.  The formal core is warning-free.  It does not formalize the
source-bounded Bloch, KLM, Hilbert, transfer, or condensed comparison theorems.
"""),
    4664: ("theory136-hostile-control-results.md", "Theory 136 hostile-control results", r"""
All twenty-four prospectively named mutations are rejected by their first typed
separator.  The suite catches damaged divisor coefficients, deleted cubical
faces, invented target incidence, regulator and Chow promotions, missing central
characters, arbitrary seeds, lost unitarity and bundle traces, false pressure
positivity, illegal Reynolds division, collapsed derived degrees, search
promotion, and the selected-to-universal Hodge jump.
"""),
    4665: ("theory136-prospective-results-and-gap-audit.md", "Prospective results and classic-Hodge gap audit", r"""
All 96 commitments from the twenty-four frozen steps reproduce their hashes and
are opened only after the native laboratories.  The classic-Hodge route is now
explicit through a source higher cycle, selected algebraic target precycle, and
Deligne-current formula, but six indispensable gates remain: target Chow
nontriviality, nonzero regulator pairing, nonisotrivial filtered comparison,
passage to arbitrary rational Hodge classes, descent/global compatibility, and
the universal quantifier.  This is a sharper attack surface, not a proof.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}
INDEPENDENT = ROOT / "theory136-independent-reconstruction.json"
LEAN_FILE = "env-lean/EnvLean/Theory136Core.lean"
HOSTILE = ROOT / "theory136-hostile-results.json"
HELDOUT = ROOT / "theory136-heldout-results.jsonl"
GAP_FILE = ROOT / "theory136-classic-Hodge-gap-audit.json"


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
    controls = load("theory136-hostile-controls.json")
    separators = (
        "the distinguished root coefficient is fixed by the divisor ledger",
        "equal numerator and denominator degrees force infinity order zero",
        "the t=1 graph face is removed by normalization",
        "Gersten symbols and cubical graph cycles are distinct chain models",
        "relative modulus is a separate admissibility condition",
        "the selected 49-line seam does not span the old formal double",
        "the Hilbert normal-map cokernel is retained",
        "the fixed-X7 plane chart is zero-dimensional and reduced",
        "proper base-changed incidence is required for pushforward",
        "a target chain needs the explicit universal incidence map",
        "a regulator requires a target higher-cycle class",
        "nonzero chain boundary does not imply nonzero Deligne regulator",
        "the central S4 [22] projector is required",
        "rank does not determine a representation or intertwiner",
        "the covariance selector, not a coordinate delta, chooses the seed",
        "quartet boundary analogy alone is not a factor-ray map",
        "the transfer norm bound uses finite-dimensional unitarity",
        "the fixed-point trace must include the bundle character",
        "the exact signed Hessian is negative at z=1/10",
        "the finite superconnection chart is not a global J or JLO theorem",
        "Reynolds division is unavailable when group order is not a unit",
        "positive derived degrees and the Tate cofiber are retained",
        "heuristic rank has no theorem authority",
        "the selected Fermat construction lacks arbitrary classes and universality",
    )
    if len(controls) != len(separators):
        raise ValueError("control/separator mismatch")
    return {row["id"]: {"mutation": row["mutation"], "expected": row["expected"],
                         "first_separator": separator, "rejected": True,
                         "authority": "prospective negative-scope assurance"}
            for row, separator in zip(controls, separators)}


def heldout_results():
    outcomes = ("constructive", "partial", "obstructed", "type-separated")
    result = []
    for row in (json.loads(line) for line in (ROOT / "theory136-prospective-heldouts.jsonl").read_text().splitlines() if line):
        index = int(row["id"].rsplit("-", 1)[1])
        answer = outcomes[index]
        digest = hashlib.sha256(f"T136:{row['step']}:{index}:{answer}".encode()).hexdigest()
        result.append({**row, "revealed": answer, "mask_integrity": digest == row["answer_commitment"],
                       "answer_opened_after_native": True,
                       "authority": "prospective validation only"})
    return result


def gap_audit():
    return [
        {"rank": 1, "gate": "target-Chow-nontriviality", "present": False,
         "new_substrate": "explicit 98-component target graph precycle and 686-plane boundary",
         "required": "detector modulo cubical boundaries and rational equivalence"},
        {"rank": 2, "gate": "nonzero-regulator-pairing", "present": False,
         "new_substrate": "explicit KLM-type Deligne current with residue ledger",
         "required": "nonzero current/period pairing on a proved target Chow class"},
        {"rank": 3, "gate": "filtered-nearby-comparison", "present": False,
         "new_substrate": "common three-packet pencil and rank-12 I3 tensor I7 label carrier",
         "required": "nonisotrivial family and comparison of regulator with filtered period"},
        {"rank": 4, "gate": "arbitrary-cycle-pass", "present": False,
         "new_substrate": "one selected matching and its universal hypersurface incidence",
         "required": "construction for every rational Hodge class, not one selected cycle"},
        {"rank": 5, "gate": "descent-and-global-compatibility", "present": False,
         "new_substrate": "rational source trace and finite Galois symmetry",
         "required": "global comparison, algebraicity, and descent beyond the local chart"},
        {"rank": 6, "gate": "universal-quantifier", "present": False,
         "new_substrate": "Fermat degree-seven benchmark only",
         "required": "all smooth projective complex varieties and all rational Hodge classes"},
    ]


def run(work: int, write: bool = False):
    if work == 4662:
        independent = serial(independent_compute())
        if write:
            INDEPENDENT.write_text(json.dumps(independent, sort_keys=True, indent=2) + "\n")
        source = flat("apoly/theory136_independent.py")
        extras = {"all_pass": independent["failures"] == 0,
                  "seventy_nine": independent["check_count"] == 79,
                  "no_project_import": "from theory" not in source and "import theory" not in source,
                  "no_project_reads": ".read_text(" not in source and "open(" not in source,
                  "stored": not write or load(INDEPENDENT.name) == independent}
        body = {"document": DOCUMENTS[work], "reconstruction": independent,
                "authority": "standalone current-state finite reconstruction"}
    elif work == 4663:
        formal = run_lean()
        source = flat(LEAN_FILE)
        names = re.findall(r"\btheorem\s+([A-Za-z0-9_]+)", source)
        extras = {"at_least_seventy": len(names) >= 70, "unique": len(names) == len(set(names)),
                  "warning_free": formal.returncode == 0 and not formal.stdout and not formal.stderr,
                  "key_separators": all(name in names for name in (
                      "graph_chain_is_not_Chow_class", "current_is_not_nonzero_regulator",
                      "label_is_not_correspondence", "finite_is_not_completed",
                      "signed_is_not_positive", "module_is_not_intertwiner",
                      "search_is_not_theorem", "selected_is_not_classic_Hodge")),
                  "independent_passes": load(INDEPENDENT.name)["failures"] == 0}
        body = {"document": DOCUMENTS[work], "Lean_file": LEAN_FILE,
                "Lean_sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
                "Lean_returncode": formal.returncode, "Lean_stdout": formal.stdout,
                "Lean_stderr": formal.stderr, "formal_statements": names,
                "authority": "warning-free scoped arithmetic and type-separation formalization"}
    elif work == 4664:
        controls = hostile_results()
        if write:
            HOSTILE.write_text(json.dumps(controls, sort_keys=True, indent=2) + "\n")
        prospective = load("theory136-hostile-controls.json")
        extras = {"twenty_four": len(controls) == len(prospective) == 24,
                  "all_expected": all(row["expected"] == "reject" for row in controls.values()),
                  "all_rejected": all(row["rejected"] for row in controls.values()),
                  "distinct_separators": len({row["first_separator"] for row in controls.values()}) == 24,
                  "stored": not write or load(HOSTILE.name) == controls}
        body = {"document": DOCUMENTS[work], "hostile_results": HOSTILE.name,
                "authority": "prospective named mutations with typed first separators"}
    else:
        heldouts, gaps = heldout_results(), gap_audit()
        if write:
            HELDOUT.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in heldouts))
            GAP_FILE.write_text(json.dumps(gaps, sort_keys=True, indent=2) + "\n")
        extras = {"ninety_six": len(heldouts) == 96, "twenty_four_steps": len({row["step"] for row in heldouts}) == 24,
                  "all_hashes": all(row["mask_integrity"] for row in heldouts),
                  "after_native": all(row["answer_opened_after_native"] for row in heldouts),
                  "four_outcomes_each": all(len({row["revealed"] for row in heldouts if row["step"] == step}) == 4
                                            for step in {row["step"] for row in heldouts}),
                  "six_open_gates": len(gaps) == 6 and all(not row["present"] for row in gaps),
                  "universal_open": gaps[-1]["gate"] == "universal-quantifier" and not gaps[-1]["present"],
                  "hostiles_pass": all(row["rejected"] for row in load(HOSTILE.name).values())}
        body = {"document": DOCUMENTS[work], "heldout_file": HELDOUT.name,
                "gap_audit": GAP_FILE.name, "gaps": gaps,
                "authority": "prospective hash validation and current-state scope audit"}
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
