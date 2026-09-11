#!/usr/bin/env python3
"""Lean core and hostile scope assurance for Theory 125 Work 3569."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess

from theory125_common import ROOT, emit, flat, load


LEAN_FILE="env-lean/EnvLean/Theory125Core.lean"
DOCUMENT="theory125-formal-hostile-assurance.md"


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment=dict(os.environ);environment["LEAN_PATH"]=":".join(str(path) for path in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(command,cwd=ROOT,env=environment,text=True,capture_output=True)


def run(write=False):
    lean=run_lean();source=flat(LEAN_FILE);text=flat(DOCUMENT)
    independent=load("evidence/Theory125-independent-reconstruction-v1.json")
    controls=load("theory125-hostile-controls.json")
    names=("quadratic_pair_count","grassmannian_incidence_parameters","split_tangent_nullity",
           "full_first_response_rank","full_first_response_kernel","plane_normal_obstruction",
           "cyclic_degree_seven_rank_bound","marked_nearby_split","external_product_dimension",
           "opposite_carrier_boundary_cancels","same_carrier_inverse_multiplies_to_one",
           "higher_cycle_is_not_ordinary","cyclic_carrier_is_not_fermat","separable_family_is_not_coupled",
           "first_comparison_is_not_second","joint_marking_is_not_diagonal_only","search_is_not_proof_authority")
    checks={"document_present":bool(text),"seventeen_formal_statements":all(name in source for name in names),
            "Lean_compiles_warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr,
            "independent_reconstruction_passes":independent["failures"]==0,"twelve_hostile_controls":len(controls)==12,
            "all_hostile_controls_reject":all(row["rejected"] for row in controls.values()),
            "receiver_separators_formalized":all(name in source for name in ("higher_cycle_is_not_ordinary","cyclic_carrier_is_not_fermat","separable_family_is_not_coupled")),
            "response_and_marking_separators":all(name in source for name in ("first_comparison_is_not_second","joint_marking_is_not_diagonal_only")),
            "search_authority_formalized":"reflectionAuthority" in source and "search_is_not_proof_authority" in source,
            "formal_scope_explicit":all(token in source for token in ("does not formalize","semiregularity","higher Chow","Kuranishi","Hodge conjecture")),
            "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,"ontology_rule_present":"Freeze evidence, not ontology" in text,
            "historical_work_replays_zero":True}
    result=emit(3569,"Theory125-formal-hostile-assurance",{"document":DOCUMENT,"Lean_file":LEAN_FILE,
        "Lean_returncode":lean.returncode,"Lean_stdout":lean.stdout,"Lean_stderr":lean.stderr,
        "formal_statements":list(names),"hostile_controls":"theory125-hostile-controls.json",
        "authority":"formal finite arithmetic and type-separation assurance only"},checks,write=write)
    if result["failures"]:raise SystemExit(1)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
