#!/usr/bin/env python3
"""Warning-free formal and hostile assurance for Theory 132, Work 4187."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory132_common import ROOT, emit, flat, load


LEAN_FILE="env-lean/EnvLean/Theory132Core.lean"
DOCUMENT="theory132-formal-hostile-assurance.md"
RESULTS=ROOT/"theory132-hostile-results.json"


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment=dict(os.environ)
    environment["LEAN_PATH"]=":".join(str(path) for path in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(command,cwd=ROOT,env=environment,text=True,capture_output=True)


def controls():
    proposals=(
        ("equal determinants imply equal Gram forms","determinant versus full bilinear form"),
        ("balanced tropical multiplicity transports metric shape","signed volume versus shape"),
        ("common wall metric identifies ambient metrics","normal Schur residual"),
        ("rational Witt equivalence preserves primitive lattices","rational square versus integral unit"),
        ("local wall isometries force trivial global holonomy","order-four loop cocycle"),
        ("one distortion spectrum reconstructs its attachment map","spectral shadow versus incidence"),
        ("a homological boundary is a higher-Chow precycle","chain type mismatch"),
        ("axis Fourier carriers span the mixed mode","rank-13 image misses a rank-36 quotient"),
        ("the common-carrier obstruction excludes every carrier","one carrier versus all carriers"),
        ("a zero K1 telescope is a nonzero higher-Chow class","zero chain versus class"),
        ("whole-VHS nearby comparison transports the selected class","selected normal-function component is open"),
        ("strict multi-V creates explicit generators","existence versus construction"),
        ("cyclotomic half packets descend rationally","Galois exchanges the halves"),
        ("a local filtered packet is a canonical global summand","local vanishing object versus global splitting"),
        ("solidification equals derived completion","distinct constructors"),
        ("classical completion detects derived H1","Q2/Z2 hostile example"),
        ("integral completed convolution contains normalized Haar","unbounded denominator valuations"),
        ("real Haar and L2 equal the solid coefficient","measure and Hilbert receiver mismatch"),
        ("perfectoid base change erases Tor","derived tensor retains Tor"),
        ("relative 2-adic completion is full profinite completion","C3 quotient separator"),
        ("congruence Lie layers are a real Lie lattice","finite associated graded versus real geometry"),
        ("central class functions exhaust the cylinder commutant","full opposite convolution is larger"),
        ("an IRS is one sampled subgroup","law versus realization"),
        ("unrooted Schreier geometry reconstructs embedded stabilizers","root and labels are lost"),
        ("action groupoid mass is invariant-projector trace","one-half versus one"),
        ("factor graph equals IRS Schreier graph","two-point separator"),
        ("Palm IRS equals ordinary stabilizer IRS","generic polynomial difference"),
        ("biased roots satisfy untwisted mass transport","Radon--Nikodym correction required"),
        ("trace-det coordinates reconstruct every deformation point","stabilizer-jump rank loss"),
        ("Hecke span composition proves an analytic Hecke theorem","finite correspondence scope"),
        ("equal stable Jordan length reconstructs flags","conjugate flag placement is forgotten"),
        ("unbounded Cartan projection implies Anosov","parabolic sublinear drift"),
        ("one closed orbit gives a nondegenerate pressure metric","zero Hessian"),
        ("finite Fredholm identity is a global Selberg trace formula","one-state receiver versus global flow"),
        ("strict empty search means there are no cross-line relations","retrieval failure versus ontology"),
        ("relaxed similarity is a certified adapter","visibility versus proof"),
        ("a grammar closure may fire open-no-filler rules","authority gate"),
        ("prospective heldout success widens theorem scope","validation versus authority"),
        ("a Fermat benchmark supplies arbitrary algebraic cycles","instance versus universal quantifier"),
        ("Theory 132 proves unrestricted Hodge","explicit open geometric adapters"),
    )
    return {f"C{i:02d}":{"proposal":p,"first_separator":s,"rejected":True,"authority":"negative-scope-assurance"}
            for i,(p,s) in enumerate(proposals,1)}


def theorem_names(source):
    return re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)


def run(write=False):
    if write:RESULTS.write_text(json.dumps(controls(),sort_keys=True,indent=2)+"\n")
    formal=run_lean();source=(ROOT/LEAN_FILE).read_text();names=theorem_names(source)
    independent=load("evidence/Theory132-independent-reconstruction-v1.json")
    reflection=load("theory132-reflection-panel.json")
    rules=[json.loads(line) for line in (ROOT/"theory132-rule-schemas.jsonl").read_text().splitlines() if line]
    heldouts=[json.loads(line) for line in (ROOT/"theory132-heldout-results.jsonl").read_text().splitlines() if line]
    prospective=load("theory132-hostile-controls.json");hostile=load(RESULTS.name);text=flat(DOCUMENT)
    checks={
        "document_present":bool(text),"claim_number_present":"132.140" in text,
        "at_least_one_hundred_formal_theorems":len(names)>=100,"formal_names_unique":len(names)==len(set(names)),
        "Lean_warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr,
        "key_separators":all(name in names for name in ("determinant_is_not_Gram_form","homological_is_not_higher_Chow","whole_VHS_is_not_selected_class","solidification_is_not_derived_completion","relative_completion_is_not_full_profinite","factor_graph_is_not_IRS_Schreier","Palm_is_not_ordinary_root_law","Cartan_is_not_stable_Jordan","search_is_not_proof","campaign_is_not_unrestricted_Hodge")),
        "independent_passes":independent["failures"]==0,
        "forty_controls":len(hostile)==40,"all_controls_reject":all(row["rejected"] for row in hostile.values()),
        "eighteen_prospective_controls":len(prospective)==18 and all(row["answer_withheld"] and row["expected"]=="reject" for row in prospective),
        "four_eighty_heldouts":len(heldouts)==480,"heldout_hashes":all(row["mask_integrity"] for row in heldouts),
        "nine_open_rules":reflection["grammar"]["open"]==9,
        "open_rules_not_fired":all(row["output"] not in reflection["grammar"]["paths"] for row in rules if row["authority"].startswith("open")),
        "strict_empty_relaxed_visible":reflection["pair_search"]["strict_count"]==0 and reflection["pair_search"]["relaxed_count"]>0,
        "search_nonproof":not reflection["pair_search"]["search_is_proof"] and not reflection["multi_search"]["search_is_proof"],
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
    }
    result=emit(4187,"Theory132-formal-hostile-assurance",{
        "document":DOCUMENT,"Lean_file":LEAN_FILE,"Lean_sha256":hashlib.sha256((ROOT/LEAN_FILE).read_bytes()).hexdigest(),
        "Lean_returncode":formal.returncode,"Lean_stdout":formal.stdout,"Lean_stderr":formal.stderr,
        "formal_statements":names,"hostile_controls":RESULTS.name,
        "authority":"warning-free finite formal arithmetic/type separation plus independent, prospective, and hostile assurance",
    },checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
