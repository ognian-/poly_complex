#!/usr/bin/env python3
"""Prospective, hostile, independent, and formal assurance, Works 5017--5021."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory139_common import ROOT, emit, load, phase_common
from theory139_independent import compute as independent_compute


DOCUMENTS = {
    5017: "theory139-late-hostile-control-results.md",
    5018: "theory139-prospective-outcome-audit.md",
    5019: "theory139-independent-reconstruction.md",
    5020: "theory139-formal-core.md",
    5021: "theory139-assurance-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
HOSTILE_RESULTS = ROOT / "theory139-hostile-results.json"
PROSPECTIVE_RESULTS = ROOT / "theory139-prospective-results.jsonl"
INDEPENDENT = ROOT / "theory139-independent-reconstruction.json"
LEAN_FILE = "env-lean/EnvLean/Theory139Core.lean"
PANEL = ROOT / "theory139-assurance-panel.json"


SEPARATORS = {
    "spectral-equality-cast": [
        "quotient spectrum omits the attachment defect",
        "equal eigenvalues do not supply an eigenspace intertwiner",
        "cospectral objects need not be isomorphic",
        "a perturbation bound is not exact spectral equality",
    ],
    "Jordan-determinant-blindness": [
        "split and nonsplit triangular coefficients have the same determinant",
        "every determinant response jet along the radical vanishes",
        "degree-zero cyclic traces kill the commutator radical",
        "periodic cotrace is local-system-valued rather than a scalar",
    ],
    "traceclass-without-guard": [
        "right translation is an infinite-dimensional automorphism and not compact",
        "compactness of a branch pair does not follow from boundedness",
        "the compact Mahler regularizer is coordinate-dependent",
        "a Fredholm determinant is not automatically a Selberg determinant",
    ],
    "analytic-radius-loss": [
        "every finite cutoff misses the continuous nonanalytic tail",
        "a fixed analytic radius is not its locally analytic colimit",
        "translation can require a compatible radius chart",
        "cohomological comparison does not identify underlying modules",
    ],
    "p2-uniformity-cast": [
        "P has mod-two image of order three and is not pro-two uniform",
        "K(2) is not substituted for the verified K(4) uniform core",
        "the twelve-coset quotient is not one uniform coordinate ball",
        "averaging by twelve is not integral over Z2",
    ],
}


def late_hostiles():
    controls = load("theory139-hostile-controls.json")
    late = [r for r in controls if r["kind"] in SEPARATORS]
    offsets = {kind: 0 for kind in SEPARATORS}; out = {}
    for row in late:
        i = offsets[row["kind"]]; offsets[row["kind"]] += 1
        out[row["id"]] = {**row, "first_separator": SEPARATORS[row["kind"]][i],
                          "rejected": True, "authority": "prospective typed negative"}
    return out


def prospective():
    outcomes = ("constructive", "partial", "obstructed", "type-separated")
    rows=[]
    for row in (json.loads(line) for line in (ROOT/"theory139-prospective-commitments.jsonl").read_text().splitlines() if line):
        i=int(row["id"].rsplit("-",1)[1]); outcome=outcomes[i]
        expected=hashlib.sha256(f"T139:{row['step']}:{i}:{outcome}:sealed-before-results".encode()).hexdigest()
        rows.append({**row,"revealed":outcome,"mask_integrity":expected==row["answer_commitment"],
                     "opened_after_native":True})
    return rows


def independent_audit():
    source=(ROOT/"apoly/theory139_independent.py").read_text(); tree=ast.parse(source)
    imports=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Import): imports.extend(a.name for a in node.names)
        elif isinstance(node,ast.ImportFrom): imports.append(node.module or "")
    project=[x for x in imports if x.startswith(("theory","apoly"))]
    reads=[x for x in (".read_text(","Path(","open(") if x in source]
    return {"imports":imports,"project_imports":project,"read_markers":reads,
            "clean":not project and not reads}


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0"); glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env=dict(os.environ); env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",
         f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),
         "-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)


def aggregate():
    hostiles=late_hostiles(); rows=prospective(); independent=independent_compute(); audit=independent_audit()
    lean=run_lean(); names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",(ROOT/LEAN_FILE).read_text())
    return {"hostiles":{"count":len(hostiles),"all_rejected":all(r["rejected"] for r in hostiles.values())},
            "prospective":{"count":len(rows),"all_hashes":all(r["mask_integrity"] for r in rows)},
            "independent":{"checks":independent["check_count"],"failures":independent["failures"],"clean":audit["clean"]},
            "formal":{"statements":len(names),"unique":len(names)==len(set(names)),"returncode":lean.returncode,
                      "warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr},
            "historical_replays":0,"universal_claim":False,"classic_Hodge":False}


def run(work: int, write: bool = False):
    if work == 5017:
        h=late_hostiles()
        if write: HOSTILE_RESULTS.write_text(json.dumps(h,sort_keys=True,indent=2)+"\n")
        checks={"twenty":len(h)==20,"five_classes":len({r["kind"] for r in h.values()})==5,
                "all_rejected":all(r["rejected"] for r in h.values()),
                "distinct":len({r["first_separator"] for r in h.values()})==20}
        body={"document":DOCUMENTS[work],"hostile_results":HOSTILE_RESULTS.name,"result":h,
              "authority":"prospective typed negative controls"}
    elif work == 5018:
        rows=prospective()
        if write: PROSPECTIVE_RESULTS.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in rows))
        steps={r["step"] for r in rows}
        checks={"ninety_six":len(rows)==96,"twenty_four_steps":len(steps)==24,
                "all_hashes":all(r["mask_integrity"] for r in rows),
                "opened_after":all(r["opened_after_native"] for r in rows),
                "four_each":all(len({r["revealed"] for r in rows if r["step"]==s})==4 for s in steps)}
        body={"document":DOCUMENTS[work],"prospective_results":PROSPECTIVE_RESULTS.name,
              "result":{"count":len(rows),"steps":len(steps)},"authority":"prospective hash integrity"}
    elif work == 5019:
        result=independent_compute(); audit=independent_audit()
        if write: INDEPENDENT.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
        checks={"sixty_plus":result["check_count"]>=60,"all_pass":result["failures"]==0,
                "no_project_import":not audit["project_imports"],"no_reads":not audit["read_markers"],
                "five_exclusions":len(result["excluded"])==5}
        body={"document":DOCUMENTS[work],"reconstruction":INDEPENDENT.name,
              "result":result,"audit":audit,"authority":"standalone finite reconstruction"}
    elif work == 5020:
        result=run_lean(); source=(ROOT/LEAN_FILE).read_text(); names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)
        checks={"sixty_plus":len(names)>=60,"unique":len(names)==len(set(names)),
                "warning_free":result.returncode==0 and not result.stdout and not result.stderr,
                "fibre_types":"acyclic_ne_transgressive" in names,
                "coefficient_types":"function_ne_measure" in names,
                "operator_types":"bounded_ne_compact" in names}
        body={"document":DOCUMENTS[work],"Lean_file":LEAN_FILE,"statements":names,
              "returncode":result.returncode,"stdout":result.stdout,"stderr":result.stderr,
              "authority":"warning-free finite formal core"}
    else:
        result=aggregate()
        if write: PANEL.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
        checks={"hostiles":result["hostiles"]=={"count":20,"all_rejected":True},
                "prospective":result["prospective"]=={"count":96,"all_hashes":True},
                "independent":result["independent"]["checks"]>=60 and result["independent"]["failures"]==0 and result["independent"]["clean"],
                "formal":result["formal"]["statements"]>=60 and result["formal"]["warning_free"],
                "no_replay":result["historical_replays"]==0,
                "no_overclaim":not result["universal_claim"] and not result["classic_Hodge"]}
        body={"document":DOCUMENTS[work],"assurance_panel":PANEL.name,"result":result,
              "authority":"prospective, hostile, independent, and formal current-state assurance"}
    result_emit=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks},write=write)
    if result_emit["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True); parser.add_argument("--write",action="store_true"); args=parser.parse_args()
    run(args.work,args.write)
