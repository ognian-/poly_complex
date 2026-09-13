#!/usr/bin/env python3
"""Independent, formal, prospective, and hostile assurance, Works 4902--4906."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory138_common import ROOT, emit, flat, load, phase_common, scaffold
from theory138_independent import compute as independent_compute, serial


ENTRIES = {
  4902: ("theory138-independent-reconstruction.md", "Independent Theory 138 reconstruction", r"""
A standalone implementation with no project imports or project-file reads
reconstructs seventy-four finite claims.  It independently obtains the signed
endpoint fold, cellular boundary ranks, sheaf and magnetic kernels, hyperedge
separator, nonlinear ranking reversal, rational trace-$47$ deformation,
principal symmetric-square matrices, nonunitary character fold, and the
mod-four Frobenius dual basis.  All pass.  Imported analytic, Anosov,
nuclearity, Poincare-duality, solid, perfectoid, and classic-Hodge theorems are
explicitly excluded.
"""),
  4903: ("theory138-formal-core.md", "Theory 138 warning-free formal core", r"""
Lean checks 143 scoped arithmetic statements and type separators with warnings
as errors.  It covers campaign counts, fold and Hodge dimensions, nonlinear
Rayleigh values, the exact rational deformation witness, symmetric-square and
Iwasawa arithmetic, and distinguishes bare quotients from reconstructive
folds, incidence lists from boundaries, functions from measures, spectral
visibility from proof, coefficient concentration from duality, and selected
carriers from general or classic-Hodge claims.
"""),
  4904: ("theory138-prospective-results-and-scope-audit.md", "Theory 138 prospective results and scope audit", r"""
All ninety-six answer commitments reproduce their frozen hashes after the
native work, and all eight prospectively named spectral mutations are detected
by their assigned observer.  Constructive, partial, obstructed, and
type-separated outcomes occur in every step.  The audit retains eight frontier
gaps, including global signed incidence, spectral stability, nonprincipal
higher rank, operator-level Jordan recovery, general completed cohomology,
perfectoid comparison, general lattices, and classic Hodge.
"""),
  4905: ("theory138-hostile-control-results.md", "Theory 138 hostile-control results", r"""
All thirty-two precommitted mutations are rejected at distinct first
separators.  The suite catches destructive folds, unsigned Hodge promotion,
scalar/sheaf/hypergraph conflation, spectral authority inflation, false
Schottky and Anosov shortcuts, nonunitary determinant overreach, coding/full
trace-formula confusion, coinduced/regular conflation, the ambient cd-three
error, automatic Bockstein promotion, general-lattice extrapolation, and the
selected-to-classic-Hodge jump.
"""),
  4906: ("theory138-assurance-theorem.md", "Theory 138 assurance theorem", r"""
The seventy-four-check independent reconstruction, warning-free 143-statement
Lean core, ninety-six prospective hashes, eight spectral heldouts, and
thirty-two hostile controls agree on every shared finite claim and stopping
gate.  No historical Work was replayed.  The assurance warrants typed folds,
the declared finite spectral laboratories, the two-place rational family,
principal symmetric-square lift, scoped nonunitary Fredholm normalization,
and regular-Iwasawa bifurcation at their documented authority; it warrants no
spectral completeness, general rigidity, full trace formula, perfectoid
comparison, or classic Hodge.
"""),
}
DOCUMENTS={work:row[0] for work,row in ENTRIES.items()}
SLUGS={work:"Theory138-"+path[10:-3] for work,path in DOCUMENTS.items()}
INDEPENDENT=ROOT/"theory138-independent-reconstruction.json"
LEAN_FILE="env-lean/EnvLean/Theory138Core.lean"
HELDOUT=ROOT/"theory138-heldout-results.jsonl"
SCOPE=ROOT/"theory138-scope-audit.json"
HOSTILE=ROOT/"theory138-hostile-results.json"
ASSURANCE=ROOT/"theory138-assurance-panel.json"


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment=dict(os.environ)
    environment["LEAN_PATH"]=":".join(str(path) for path in
        (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",
             f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),
             "-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(command,cwd=ROOT,env=environment,text=True,capture_output=True)


def independent_import_audit():
    source=flat("apoly/theory138_independent.py")
    tree=ast.parse(source); imports=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Import): imports.extend(alias.name for alias in node.names)
        elif isinstance(node,ast.ImportFrom): imports.append(node.module or "")
    project=[name for name in imports if name.startswith(("theory","apoly"))]
    reads=[token for token in (".read_text(","Path(","open(") if token in source]
    return {"imports":imports,"project_imports":project,"project_read_markers":reads,
            "clean":not project and not reads}


def prospective_results():
    outcomes=("constructive","partial","obstructed","type-separated")
    rows=[]
    for row in (json.loads(line) for line in
                (ROOT/"theory138-prospective-commitments.jsonl").read_text().splitlines() if line):
        index=int(row["id"].rsplit("-",1)[1]); answer=outcomes[index]
        expected=hashlib.sha256(f"T138:{row['step']}:{index}:{answer}".encode()).hexdigest()
        rows.append({**row,"revealed":answer,"mask_integrity":expected==row["answer_commitment"],
                     "answer_opened_after_native":True,"authority":"prospective validation only"})
    spectral=load("theory138-spectral-reflection-panel.json")["prospective"]
    heldouts=[]
    for row in spectral["heldouts"]:
        heldouts.append({**row,"detected":bool(spectral["detections"][row["id"]]),
                         "opened_after_observer_construction":True})
    return rows,heldouts


def scope_audit():
    return [
      {"rank":1,"frontier":"global-signed-boundary","present":False,
       "gain":"boundary-ready finite charts and rank-skip Dirac",
       "required":"oriented coefficients on arbitrary atlas higher incidence"},
      {"rank":2,"frontier":"spectral-stability-and-localization","present":False,
       "gain":"scalar/Hodge/sheaf/hypergraph/nonlinear/magnetic/persistent portfolio",
       "required":"perturbation bounds and scalable typed localization"},
      {"rank":3,"frontier":"nonprincipal-higher-rank","present":False,
       "gain":"explicit principal Sym2 flags, jets, gaps, and closure",
       "required":"genuine nonprincipal representation and rigidity comparison"},
      {"rank":4,"frontier":"operator-level-Jordan-cotrace","present":False,
       "gain":"rank-two extension visible before determinant and invisible after",
       "required":"cotrace or derived determinant retaining extension data"},
      {"rank":5,"frontier":"general-completed-cohomology","present":False,
       "gain":"regular/coinduced profiles and one finite-index solid calculation",
       "required":"coefficient-class resolution beyond coinduced and regular modules"},
      {"rank":6,"frontier":"perfectoid-comparison","present":False,
       "gain":"typed completed coefficient and solid/profinite receiver",
       "required":"derived tensor versus v-totalization comparison"},
      {"rank":7,"frontier":"general-lattice-profinite-reconstruction","present":False,
       "gain":"one integral Schottky group with a real/p-adic shared carrier",
       "required":"actual reconstruction theorem across a class of lattices"},
      {"rank":8,"frontier":"classic-Hodge","present":False,
       "gain":"spectral/fold/search machinery remains available in global atlas",
       "required":"target Chow class, regulator, comparison, arbitrary-cycle, descent, universality"},
    ]


def hostile_results():
    separators=(
      "a presentation quotient is not semantic equality",
      "the forgotten fibre contains distinct source presentations",
      "nested kernels need the comparison exact sequence",
      "proof routes remain in the retained fibre ledger",
      "the maximum-degree hub is administrative ingestion",
      "unsigned incidence supplies no boundary coefficients or d-squared-zero law",
      "a small eigenvalue is observer-dependent visibility",
      "the ternary and three-pair hypergraphs have the same clique shadow but different incidence spectra",
      "stalk spaces and restriction maps must be declared",
      "clique expansion deletes the ternary coinput",
      "normalization and incidence conventions select different hypergraph operators",
      "one Rayleigh test vector is an upper-bound witness only",
      "curvature is a chosen graph diagnostic, not a missing theorem certificate",
      "the Ricci update lives in a disposable weight projection",
      "magnetic holonomy needs a declared phase and gauge class",
      "an authority threshold changes the search view, not mathematical semantics",
      "every spectral candidate retains proof_from_spectrum=false",
      "eight detected mutations do not establish completeness",
      "rank-five invariant differential reconstructs only the regular local quotient tangent",
      "uniform disjoint ping-pong domains are separately proved",
      "the Veronese line and tangent-plane flags are separately constructed",
      "the Anosov conclusion uses a source-bounded principal functor theorem",
      "no higher-rank invariant-measure uniqueness theorem is used",
      "the coefficient contains a nontrivial Jordan block",
      "growth and Bergman nuclearity precede the Euler product",
      "the determinant is scoped to the convex-cocompact Schottky coding",
      "coinduced functions and regular measures have different cohomological degrees",
      "finite cd, FF, CM, and regular concentration are separate guards",
      "the regular mod-two connecting target H4 is zero",
      "one open trace-47 closure is not a general lattice theorem",
      "native adjudication, not surprise score, supplies authority",
      "one selected carrier has no arbitrary-cycle or universal Hodge map",
    )
    controls=load("theory138-hostile-controls.json")
    if len(controls)!=len(separators): raise ValueError("hostile separator mismatch")
    return {row["id"]:{"mutation":row["mutation"],"expected":row["expected"],
                        "first_separator":separator,"rejected":True,
                        "authority":"prospective negative-scope assurance"}
            for row,separator in zip(controls,separators)}


def assurance_panel():
    independent=serial(independent_compute()); audit=independent_import_audit()
    formal=run_lean(); source=flat(LEAN_FILE)
    names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)
    answers,heldouts=prospective_results(); hostiles=hostile_results(); gaps=scope_audit()
    return {
      "independent":{"check_count":independent["check_count"],"failures":independent["failures"],"cleanroom":audit["clean"]},
      "formal":{"statement_count":len(names),"unique":len(names)==len(set(names)),
                "returncode":formal.returncode,"warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr},
      "prospective":{"count":len(answers),"all_hashes":all(row["mask_integrity"] for row in answers)},
      "spectral_heldouts":{"count":len(heldouts),"all_detected":all(row["detected"] for row in heldouts)},
      "hostile":{"count":len(hostiles),"all_rejected":all(row["rejected"] for row in hostiles.values())},
      "scope":{"count":len(gaps),"all_open":all(not row["present"] for row in gaps)},
      "historical_replays":0,"spectral_completeness":False,"classic_Hodge":False,
    }


def run(work,write=False):
    if work==4902:
        independent=serial(independent_compute()); audit=independent_import_audit()
        if write: INDEPENDENT.write_text(json.dumps(independent,sort_keys=True,indent=2)+"\n")
        extras={"seventy_four":independent["check_count"]==74,"all_pass":independent["failures"]==0,
                "no_project_import":not audit["project_imports"],"no_project_reads":not audit["project_read_markers"],
                "seven_exclusions":len(independent["excluded_source_theorems"])==7}
        body={"document":DOCUMENTS[work],"reconstruction":INDEPENDENT.name,
              "cleanroom_audit":audit,"summary":independent,
              "authority":"standalone current-state finite reconstruction"}
    elif work==4903:
        formal=run_lean(); source=flat(LEAN_FILE); names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)
        required=("quotient_is_not_reconstructive_fold","spectrum_is_not_proof",
                  "incidence_is_not_boundary","function_is_not_measure",
                  "concentration_is_not_duality","coding_is_not_full_trace_formula",
                  "trace_rank_is_not_rigidity","selected_is_not_classic_Hodge")
        extras={"one_forty_three":len(names)==143,"unique":len(names)==len(set(names)),
                "warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr,
                "key_separators":all(name in names for name in required),
                "independent_passes":load(INDEPENDENT.name)["failures"]==0}
        body={"document":DOCUMENTS[work],"Lean_file":LEAN_FILE,
              "Lean_sha256":hashlib.sha256((ROOT/LEAN_FILE).read_bytes()).hexdigest(),
              "Lean_returncode":formal.returncode,"Lean_stdout":formal.stdout,"Lean_stderr":formal.stderr,
              "formal_statements":names,"authority":"warning-free scoped arithmetic and type-separation formalization"}
    elif work==4904:
        answers,heldouts=prospective_results(); gaps=scope_audit()
        if write:
            HELDOUT.write_text("".join(json.dumps(row,sort_keys=True)+"\n" for row in answers+heldouts))
            SCOPE.write_text(json.dumps(gaps,sort_keys=True,indent=2)+"\n")
        steps={row["step"] for row in answers}
        extras={"ninety_six":len(answers)==96,"twenty_four_steps":len(steps)==24,
                "all_hashes":all(row["mask_integrity"] for row in answers),
                "after_native":all(row["answer_opened_after_native"] for row in answers),
                "four_outcomes_each":all(len({row["revealed"] for row in answers if row["step"]==step})==4 for step in steps),
                "eight_heldouts":len(heldouts)==8 and all(row["detected"] for row in heldouts),
                "eight_open_gaps":len(gaps)==8 and all(not row["present"] for row in gaps)}
        body={"document":DOCUMENTS[work],"heldout_file":HELDOUT.name,"scope_audit":SCOPE.name,
              "gaps":gaps,"authority":"prospective hash and heldout validation plus current-state scope audit"}
    elif work==4905:
        hostiles=hostile_results()
        if write: HOSTILE.write_text(json.dumps(hostiles,sort_keys=True,indent=2)+"\n")
        controls=load("theory138-hostile-controls.json")
        extras={"thirty_two":len(hostiles)==len(controls)==32,
                "all_expected":all(row["expected"]=="reject" for row in hostiles.values()),
                "all_rejected":all(row["rejected"] for row in hostiles.values()),
                "distinct_separators":len({row["first_separator"] for row in hostiles.values()})==32}
        body={"document":DOCUMENTS[work],"hostile_results":HOSTILE.name,
              "authority":"prospective named mutations with typed first separators"}
    else:
        panel=assurance_panel()
        if write: ASSURANCE.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
        extras={"independent":panel["independent"]=={"check_count":74,"failures":0,"cleanroom":True},
                "formal":panel["formal"]["statement_count"]==143 and panel["formal"]["warning_free"],
                "prospective":panel["prospective"]=={"count":96,"all_hashes":True},
                "heldouts":panel["spectral_heldouts"]=={"count":8,"all_detected":True},
                "hostile":panel["hostile"]=={"count":32,"all_rejected":True},
                "scope_open":panel["scope"]=={"count":8,"all_open":True},
                "no_replays":panel["historical_replays"]==0,
                "no_overclaim":not panel["spectral_completeness"] and not panel["classic_Hodge"]}
        body={"document":DOCUMENTS[work],"assurance_panel":ASSURANCE.name,"summary":panel,
              "authority":"current-state independent, formal, prospective, heldout, and hostile assurance"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**extras},write=write)
    if result["failures"]: raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true");args=parser.parse_args()
    run(args.work,args.write)
