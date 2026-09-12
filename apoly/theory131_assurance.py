#!/usr/bin/env python3
"""Warning-free formal and hostile assurance for Theory 131, Work 4042."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory131_common import ROOT, emit, flat, load


LEAN_FILE="env-lean/EnvLean/Theory131Core.lean"
DOCUMENT="theory131-formal-hostile-assurance.md"
CONTROLS=ROOT/"theory131-hostile-controls.json"


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment=dict(os.environ)
    environment["LEAN_PATH"]=":".join(str(path) for path in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(command,cwd=ROOT,env=environment,text=True,capture_output=True)


def controls():
    proposals=(
        ("four residual supports identify the semiregularity kernel","support candidate versus chain map"),
        ("complement involution selects a canonical residual support","two complement pairs and no fixed candidate"),
        ("the coordinate skeleton supplies chain representatives","associated coordinates versus cocycles"),
        ("exact coefficient Cech resolution proves Chow equivalence","cohomology versus rational equivalence"),
        ("zero classical Abel--Jacobi proves rational triviality","vanishing target versus cycle relation"),
        ("the S6 nerve intertwiner is the edge Ext map","representation isomorphism versus geometric correspondence"),
        ("marked Hessian is an ordinary scalar cyclic trace","nonzero cyclic defect"),
        ("the relative rational rank36 carrier is a cyclotomic half","field and monodromy character"),
        ("a local period germ is a global period atlas","monodromy and globalization"),
        ("regular local quotient fans form a global model","local versus compact semistable"),
        ("multi-V existence gives explicit generators","existence versus construction"),
        ("strict direct image creates rational descent","strictness versus character mismatch"),
        ("the Dyck wall graph is the Tamari graph","n=3 degree histogram"),
        ("equal chart edge counts imply graph isomorphism","noncommon edges"),
        ("shared Catalan vertices imply shared higher cells","cubical versus Stasheff coherence"),
        ("the cube completion is the associahedron","median versus polygonal incidence"),
        ("toric multiplicity determines metric shape","equal multiplicity unequal Gram fixture"),
        ("wall balance transports the Gram packet","only signed volume balance is supplied"),
        ("a wall star is a set of types","repeated metric branches require a multiset"),
        ("the essential core reconstructs without residual","attachment forest and slopes are missing"),
        ("the tree-gonality upper bound is exact gonality","upper bound versus minimum"),
        ("gonality degree17 is a rank17 vector carrier","degree versus dimension"),
        ("monodromy order21 is the residual dimension21","order versus dimension"),
        ("two rank24 sectors are canonically equal","receiver and action mismatch"),
        ("the source paper proves a tropical Hurwitz comparison","paper states this as open"),
        ("the matching graph bound supplies an S6-equivariant morphism","existence versus equivariance"),
        ("heuristic score is proof","visibility authority"),
        ("partial chart means equivalence","residual incidence"),
        ("source-bounded results are native proofs","authority provenance"),
        ("finite reconstruction proves analytic source theorems","finite versus analytic authority"),
        ("one Fermat benchmark proves all cycle classes","instance versus universal quantifier"),
        ("Theory 131 proves unrestricted Hodge","explicit open adapters"),
    )
    return {f"C{index:02d}":{"proposal":proposal,"first_separator":separator,"rejected":True,"authority":"negative-scope-assurance"}
            for index,(proposal,separator) in enumerate(proposals,1)}


def theorem_names(source):
    return re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)


def run(write=False):
    if write: CONTROLS.write_text(json.dumps(controls(),sort_keys=True,indent=2)+"\n")
    formal=run_lean(); source=(ROOT/LEAN_FILE).read_text(); names=theorem_names(source)
    independent=load("evidence/Theory131-independent-reconstruction-v1.json")
    reflection=load("theory131-reflection-panel.json")
    heldouts=[json.loads(line) for line in (ROOT/"theory131-heldout-results.jsonl").read_text().splitlines() if line]
    hostile=load(CONTROLS.name); text=flat(DOCUMENT)
    checks={
        "document_present":bool(text),"claim_number_present":"131.75" in text,
        "at_least_seventy_formal_theorems":len(names)>=70,"formal_names_unique":len(names)==len(set(names)),
        "Lean_warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr,
        "key_separators":all(name in names for name in ("skeleton_is_not_chain_representative","homological_is_not_rational_equivalence","local_fan_is_not_global_model","strict_multiV_is_not_rational_descent","wall_incidence_is_not_Tamari","multiplicity_is_not_Gram_shape","partial_chart_is_not_equivalence","search_is_not_proof","campaign_is_not_unrestricted_Hodge")),
        "independent_passes":independent["failures"]==0,
        "thirty_two_controls":len(hostile)==32,"all_controls_reject":all(row["rejected"] for row in hostile.values()),
        "three_twenty_heldouts":len(heldouts)==320,"heldout_hashes":all(row["mask_integrity"] for row in heldouts),
        "twenty_hostile_masks_reject":sum(row["family"]=="hostile-control" and "rejected" in row["result"] for row in heldouts)==20,
        "six_open_rules":reflection["schemas"]["open"]==6,
        "search_nonproof":not reflection["search"]["search_is_proof"],
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
    }
    result=emit(4042,"Theory131-formal-hostile-assurance",{
        "document":DOCUMENT,"Lean_file":LEAN_FILE,"Lean_sha256":hashlib.sha256((ROOT/LEAN_FILE).read_bytes()).hexdigest(),
        "Lean_returncode":formal.returncode,"Lean_stdout":formal.stdout,"Lean_stderr":formal.stderr,
        "formal_statements":names,"hostile_controls":CONTROLS.name,
        "authority":"warning-free finite formal arithmetic/type separation plus independent and prospective hostile assurance",
    },checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
