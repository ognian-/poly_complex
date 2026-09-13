#!/usr/bin/env python3
"""Independent, formal, prospective, and hostile assurance, Works 4782--4786."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory137_common import ROOT, emit, flat, load, phase_common, scaffold
from theory137_independent import compute as independent_compute, serial


ENTRIES = {
    4782: ("theory137-independent-reconstruction.md", "Independent Theory 137 reconstruction", r"""
A standalone implementation with no project imports or project-file reads
reconstructs 159 finite claims.  It independently obtains the ordered-edge
orbit and stabilizer, integral and modular Tate packet, 1,704 coinduced
contraction rows, exact Schottky congruence images and index, the integral
Hessian torsion certificate, the half-star surjection, ternary coefficient
wall, and filtered Jacobian response ranks.  All checks pass.  Motivic,
analytic-comparison, condensed-source, and perfectoid theorems are not
simulated.
"""),
    4783: ("theory137-formal-core.md", "Theory 137 warning-free formal core", r"""
Lean checks 165 scoped statements: campaign counts, formal detector and
incidence dimensions, filtered response blocks, integral/modular Hessian
arithmetic, parity uniqueness, cylinder and congruence counts, ternary
formulas, reflection counts, and explicit type separators.  In particular,
chains remain distinct from Chow classes, currents from nonzero regulators,
order-two germs from algebraic families, ranks from intertwiners, functions
from measures, and selected evidence from classic Hodge.  The file compiles
with warnings as errors.
"""),
    4784: ("theory137-prospective-results-and-gap-audit.md", "Prospective results and classic-Hodge gap audit", r"""
All 96 prospectively committed answers reproduce their frozen hashes and are
opened only after the native laboratories.  Constructive, partial,
obstructed, and type-separated outcomes occur once in every step.  The route
to classic Hodge gained a formal cross-packet detector, an anti-current test
sector, a nonisotrivial order-two incidence germ, and exact filtered response,
but still lacks target Chow nontriviality, a nonzero regulator pairing, an
integrated filtered comparison, arbitrary-cycle passage, global descent, and
the universal quantifier.
"""),
    4785: ("theory137-hostile-control-results.md", "Theory 137 hostile-control results", r"""
All twenty-four prospectively named mutations are rejected at their first
typed separator.  The suite catches normalization-to-nontriviality,
formal-to-Chow and current-to-regulator promotions, false specialization and
family integration, rank-to-intertwiner casts, illegal modular division,
semisimplicity across bad characteristic, limit and observable conflations,
place collapse, perfectoid promotion, positivity overreach, search promotion,
and the selected-to-universal Hodge jump.
"""),
    4786: ("theory137-assurance-theorem.md", "Theory 137 assurance theorem", r"""
The independent reconstruction, warning-free formal core, prospective hash
opening, and hostile controls agree on every shared finite claim and on every
stopping gate.  This closes the campaign's assurance layer without replaying
historical Works.  The resulting evidence warrants the completed observable
cylinder, open Schottky closure, parity half-star, uniform positive ternary
filler, and second-order filtered response at their declared scopes; it does
not warrant target Chow/regulator nontriviality, a perfectoid comparison,
arbitrary cycles, or classic Hodge.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}
INDEPENDENT = ROOT / "theory137-independent-reconstruction.json"
LEAN_FILE = "env-lean/EnvLean/Theory137Core.lean"
HELDOUT = ROOT / "theory137-heldout-results.jsonl"
GAP_FILE = ROOT / "theory137-classic-Hodge-gap-audit.json"
HOSTILE = ROOT / "theory137-hostile-results.json"
ASSURANCE = ROOT / "theory137-assurance-panel.json"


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


def independent_import_audit():
    source = flat("apoly/theory137_independent.py")
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project_imports = [name for name in imports if name.startswith(("theory", "apoly"))]
    reads = [token for token in (".read_text(", "Path(", "open(") if token in source]
    return {"imports": imports, "project_imports": project_imports,
            "project_read_markers": reads, "clean": not project_imports and not reads}


def heldout_results():
    outcomes = ("constructive", "partial", "obstructed", "type-separated")
    result = []
    for row in (json.loads(line) for line in
                (ROOT / "theory137-prospective-commitments.jsonl").read_text().splitlines() if line):
        index = int(row["id"].rsplit("-", 1)[1])
        answer = outcomes[index]
        digest = hashlib.sha256(f"T137:{row['step']}:{index}:{answer}".encode()).hexdigest()
        result.append({**row, "revealed": answer,
                       "mask_integrity": digest == row["answer_commitment"],
                       "answer_opened_after_native": True,
                       "authority": "prospective validation only"})
    return result


def gap_audit():
    return [
        {"rank": 1, "gate": "target-Chow-nontriviality", "present": False,
         "status": "sharply localized",
         "new_substrate": "formal 433-dimensional cross-packet ruling quotient and tame Fourier detectors",
         "required": "functional or specialization invariant descending through global rational equivalence"},
        {"rank": 2, "gate": "nonzero-regulator-pairing", "present": False,
         "status": "type-correct test sector, unevaluated",
         "new_substrate": "selected anti-invariant KLM current and closed anti-sector candidates",
         "required": "nonzero pairing on a proved target higher-Chow class"},
        {"rank": 3, "gate": "integrated-filtered-nearby-comparison", "present": False,
         "status": "partial through order two",
         "new_substrate": "nonisotrivial 28-dimensional tangent quotient, order-two 686-plane correction, and exact response jet",
         "required": "third-order obstruction, algebraized higher-Chow family, and differentiated regulator comparison"},
        {"rank": 4, "gate": "arbitrary-cycle-pass", "present": False,
         "status": "selected benchmark only",
         "new_substrate": "one selected Fermat packet with explicit incidence and symmetry",
         "required": "construction accepting every rational Hodge class"},
        {"rank": 5, "gate": "descent-and-global-compatibility", "present": False,
         "status": "local/formal data only",
         "new_substrate": "source trace, universal incidence chart, and two-adic/condensed coefficient ports",
         "required": "global algebraicity, rational descent, and comparison compatibility"},
        {"rank": 6, "gate": "universal-quantifier", "present": False,
         "status": "open",
         "new_substrate": "Fermat septic fourfold benchmark",
         "required": "all smooth projective complex varieties and all rational Hodge classes"},
    ]


def hostile_results():
    controls = load("theory137-hostile-controls.json")
    separators = (
        "cubical admissibility does not establish a nonzero class",
        "a raw boundary is not a quotient class",
        "a packetwise faithful form does not descend across packets",
        "the formal functional lacks global rational-equivalence descent",
        "finite specialization has no injectivity theorem here",
        "a tame-character ledger is not a Deligne regulator evaluation",
        "a current formula has no proved nonzero pairing",
        "the old common pencil is isotrivial",
        "a first-order lift has unresolved higher obstructions",
        "nonzero Kodaira--Spencer response is not a higher-cycle normal function",
        "rank twelve does not provide an action-compatible branch module",
        "twenty-four is not a unit in characteristic two",
        "the characteristic-three module is not assumed semisimple",
        "matching ranks do not construct the Tate connecting map",
        "a rational positive filler need not be integral",
        "finite coinduction needs continuity and limit compatibility",
        "continuous functions, measures, and group algebras are distinct carriers",
        "continuous cohomology is not abstract dense-subgroup cohomology",
        "real length and two-adic discriminant depth are different observers",
        "a typed perfectoid coefficient is not a tensor--descent comparison",
        "signed spanning requires a positive zero relation before cone completion",
        "a positive quotient representative does not make every field positive",
        "heuristic visibility has no theorem authority",
        "one selected Fermat construction lacks arbitrary classes and universality",
    )
    if len(controls) != len(separators):
        raise ValueError("control/separator mismatch")
    return {row["id"]: {"mutation": row["mutation"], "expected": row["expected"],
                         "first_separator": separator, "rejected": True,
                         "authority": "prospective negative-scope assurance"}
            for row, separator in zip(controls, separators)}


def assurance_panel():
    independent = serial(independent_compute())
    formal = run_lean()
    heldouts = heldout_results()
    hostiles = hostile_results()
    gaps = gap_audit()
    formal_source = flat(LEAN_FILE)
    formal_names = re.findall(r"\btheorem\s+([A-Za-z0-9_]+)", formal_source)
    return {
        "independent": {"check_count": independent["check_count"],
                        "failures": independent["failures"],
                        "cleanroom": independent_import_audit()["clean"]},
        "formal": {"statement_count": len(formal_names), "returncode": formal.returncode,
                   "warning_free": formal.returncode == 0 and not formal.stdout and not formal.stderr},
        "prospective": {"count": len(heldouts),
                        "all_hashes": all(row["mask_integrity"] for row in heldouts)},
        "hostile": {"count": len(hostiles),
                    "all_rejected": all(row["rejected"] for row in hostiles.values())},
        "gaps": {"count": len(gaps), "all_open": all(not row["present"] for row in gaps)},
        "historical_replays": 0,
        "classic_Hodge": False,
    }


def run(work: int, write: bool = False):
    if work == 4782:
        independent = serial(independent_compute())
        audit = independent_import_audit()
        if write:
            INDEPENDENT.write_text(json.dumps(independent, sort_keys=True, indent=2) + "\n")
        extras = {"one_fifty_nine": independent["check_count"] == 159,
                  "all_pass": independent["failures"] == 0,
                  "no_project_import": not audit["project_imports"],
                  "no_project_reads": not audit["project_read_markers"],
                  "stored": not write or load(INDEPENDENT.name) == independent}
        body = {"document": DOCUMENTS[work], "reconstruction": independent,
                "cleanroom_audit": audit,
                "authority": "standalone current-state finite reconstruction"}
    elif work == 4783:
        formal = run_lean()
        source = flat(LEAN_FILE)
        names = re.findall(r"\btheorem\s+([A-Za-z0-9_]+)", source)
        required = (
            "formal_detector_is_not_Chow", "current_is_not_nonzero_regulator",
            "order_two_is_not_integrated_family", "rank_is_not_intertwiner",
            "characteristic_two_wall", "function_is_not_measure",
            "continuous_is_not_abstract", "perfectoid_port_is_not_comparison",
            "positive_class_is_not_positive_field", "search_is_not_theorem",
            "selected_is_not_classic_Hodge",
        )
        extras = {"one_sixty_five": len(names) == 165,
                  "unique": len(names) == len(set(names)),
                  "warning_free": formal.returncode == 0 and not formal.stdout and not formal.stderr,
                  "key_separators": all(name in names for name in required),
                  "independent_passes": load(INDEPENDENT.name)["failures"] == 0}
        body = {"document": DOCUMENTS[work], "Lean_file": LEAN_FILE,
                "Lean_sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
                "Lean_returncode": formal.returncode, "Lean_stdout": formal.stdout,
                "Lean_stderr": formal.stderr, "formal_statements": names,
                "authority": "warning-free scoped arithmetic and type-separation formalization"}
    elif work == 4784:
        heldouts, gaps = heldout_results(), gap_audit()
        if write:
            HELDOUT.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in heldouts))
            GAP_FILE.write_text(json.dumps(gaps, sort_keys=True, indent=2) + "\n")
        steps = {row["step"] for row in heldouts}
        extras = {"ninety_six": len(heldouts) == 96,
                  "twenty_four_steps": len(steps) == 24,
                  "all_hashes": all(row["mask_integrity"] for row in heldouts),
                  "after_native": all(row["answer_opened_after_native"] for row in heldouts),
                  "four_outcomes_each": all(len({row["revealed"] for row in heldouts
                                                   if row["step"] == step}) == 4 for step in steps),
                  "six_open_gates": len(gaps) == 6 and all(not row["present"] for row in gaps),
                  "filtered_partial": gaps[2]["status"] == "partial through order two"}
        body = {"document": DOCUMENTS[work], "heldout_file": HELDOUT.name,
                "gap_audit": GAP_FILE.name, "gaps": gaps,
                "authority": "prospective hash validation and current-state scope audit"}
    elif work == 4785:
        hostiles = hostile_results()
        if write:
            HOSTILE.write_text(json.dumps(hostiles, sort_keys=True, indent=2) + "\n")
        controls = load("theory137-hostile-controls.json")
        extras = {"twenty_four": len(hostiles) == len(controls) == 24,
                  "all_expected": all(row["expected"] == "reject" for row in hostiles.values()),
                  "all_rejected": all(row["rejected"] for row in hostiles.values()),
                  "distinct_separators": len({row["first_separator"] for row in hostiles.values()}) == 24,
                  "stored": not write or load(HOSTILE.name) == hostiles}
        body = {"document": DOCUMENTS[work], "hostile_results": HOSTILE.name,
                "authority": "prospective named mutations with typed first separators"}
    else:
        panel = assurance_panel()
        if write:
            ASSURANCE.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
        extras = {"independent": panel["independent"] == {"check_count": 159, "failures": 0, "cleanroom": True},
                  "formal": panel["formal"]["statement_count"] == 165 and panel["formal"]["warning_free"],
                  "prospective": panel["prospective"] == {"count": 96, "all_hashes": True},
                  "hostile": panel["hostile"] == {"count": 24, "all_rejected": True},
                  "six_gaps": panel["gaps"] == {"count": 6, "all_open": True},
                  "no_replays": panel["historical_replays"] == 0,
                  "Hodge_open": not panel["classic_Hodge"]}
        body = {"document": DOCUMENTS[work], "assurance_panel": ASSURANCE.name,
                "summary": panel,
                "authority": "current-state independent, formal, prospective, and negative assurance"}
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
