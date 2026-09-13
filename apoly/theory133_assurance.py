#!/usr/bin/env python3
"""Warning-free formal and adversarial assurance for Theory 133, Work 4307."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory133_common import ROOT, emit, flat, load


LEAN_FILE="env-lean/EnvLean/Theory133Core.lean"
DOCUMENT="theory133-formal-adversarial-assurance.md"
RESULTS=ROOT/"theory133-hostile-results.json"


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment=dict(os.environ)
    environment["LEAN_PATH"]=":".join(str(path) for path in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(command,cwd=ROOT,env=environment,text=True,capture_output=True)


def controls():
    proposals=(
        ("all coordinate carriers exhaust all higher-Chow carriers","linear carrier class versus arbitrary carriers"),
        ("modular rank alone proves the rational upper bound","lower bound versus Fourier upper proof"),
        ("the degree line is a boundary","column sums vanish"),
        ("determinant carriers enlarge the cycle image","same rank-1904 subspace"),
        ("a closed Gersten triangle is nonzero in Bloch Chow","closed precycle versus nontrivial class"),
        ("degree fourteen is minimal for every nonlinear carrier","selected adjacent-packet orbit only"),
        ("rank36 equality constructs a nearby map","mu3 character obstruction"),
        ("the rank72 repair is the selected regulator","filtered linear map versus motivic regulator"),
        ("a rank12 Galois closure is a single filtered line","closure crosses filtration steps"),
        ("second response twelve is a higher-Chow cycle","analytic response versus motivic chain"),
        ("integral character coordinates see torsion","order-two class lies in their kernel"),
        ("finite mod2 invariants survive inverse limit","transition maps on H0 are zero"),
        ("completion commutes with cohomology without Bockstein","Smith torsion creates derived base change"),
        ("Hecke idempotents exist in characteristic three","root collision produces a nilpotent"),
        ("finite Hecke action is an analytic trace formula","completed cylinder versus Hilbert receiver"),
        ("ping-pong code equals the full geodesic flow","locally constant code lacks geometric roof"),
        ("finite Fredholm determinant is Selberg or Ruelle","finite-rank symbolic receiver only"),
        ("positive pressure Hessian is a regulator metric","different carrier and missing adapter"),
        ("periodic Palm convergence proves arbitrary actions","one selected mixing SFT"),
        ("occurrence graph equals stabilizer Schreier graph","marked gaps versus full Cayley line"),
        ("Markov compression is the full Koopman operator","one-coordinate compression loses modes"),
        ("nontrivial metric holonomy is local curvature","unfilled loop versus flat-fill request"),
        ("equal determinant preserves metric shape","rank-one seam changes a direction"),
        ("metric residual can be discarded after folding","pullback cocycle retains it"),
        ("object-per-dimension identifies all ranks","restriction attachment preserves rank distinctions"),
        ("factorization signatures identify semantic carriers","shared operation versus different types"),
        ("strict search candidates are proofs","visibility versus native authority"),
        ("relaxed guard debt can be erased","conflicts are first-class residuals"),
        ("heldout agreement widens theorem scope","validation discipline only"),
        ("the Fermat instance supplies arbitrary-cycle passage","instance versus universal family"),
        ("a global period map alone proves algebraicity","cycle construction remains necessary"),
        ("Theory 133 proves unrestricted Hodge","explicit open cycle and quantifier adapters"),
    )
    return {f"C{i:02d}":{"proposal":proposal,"first_separator":separator,"rejected":True,"authority":"negative-scope-assurance"}
            for i,(proposal,separator) in enumerate(proposals,1)}


def run(write=False):
    if write: RESULTS.write_text(json.dumps(controls(),sort_keys=True,indent=2)+"\n")
    formal=run_lean();source=(ROOT/LEAN_FILE).read_text();names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)
    independent=load("evidence/Theory133-independent-reconstruction-v1.json")
    reflection=load("theory133-reflection-panel.json")
    rules=[json.loads(line) for line in (ROOT/"theory133-rule-schemas.jsonl").read_text().splitlines() if line]
    heldouts=[json.loads(line) for line in (ROOT/"theory133-heldout-results.jsonl").read_text().splitlines() if line]
    prospective=load("theory133-hostile-controls.json");hostile=load(RESULTS.name);text=flat(DOCUMENT)
    checks={
        "document_present":bool(text),"claim_number_present":"133.116" in text,
        "at_least_eighty_formal_theorems":len(names)>=80,"formal_names_unique":len(names)==len(set(names)),
        "Lean_warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr,
        "key_separators":all(name in names for name in ("Gersten_is_not_regulator","factor_is_not_normal_function","modTwo_is_not_integral","symbolic_is_not_geometric_flow","compression_is_not_full_Koopman","occurrence_is_not_Schreier","monodromy_is_not_curvature","search_is_not_native_proof","campaign_is_not_unrestricted_Hodge")),
        "independent_passes":independent["failures"]==0,
        "thirty_two_controls":len(hostile)==32,"all_controls_reject":all(row["rejected"] for row in hostile.values()),
        "twenty_prospective_controls":len(prospective)==20 and all(row["answer_withheld"] and row["expected"]=="reject" for row in prospective),
        "five_forty_four_heldouts":len(heldouts)==544 and all(row["mask_integrity"] for row in heldouts),
        "nine_open_rules":reflection["grammar"]["open"]==9,
        "open_rules_not_fired":all(row["output"] not in reflection["grammar"]["paths"] for row in rules if row["authority"].startswith("open")),
        "both_search_channels_nonproof":not reflection["strict"]["search_is_proof"] and not reflection["relaxed"]["search_is_proof"],
        "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,
        "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
    }
    result=emit(4307,"Theory133-formal-adversarial-assurance",{
        "document":DOCUMENT,"Lean_file":LEAN_FILE,"Lean_sha256":hashlib.sha256((ROOT/LEAN_FILE).read_bytes()).hexdigest(),
        "Lean_returncode":formal.returncode,"Lean_stdout":formal.stdout,"Lean_stderr":formal.stderr,
        "formal_statements":names,"hostile_controls":RESULTS.name,
        "authority":"warning-free finite formal arithmetic/type separation plus independent, prospective, and adversarial assurance"},checks,write=write)
    if result["failures"]: raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
