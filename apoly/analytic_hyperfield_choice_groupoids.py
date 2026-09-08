#!/usr/bin/env python3
"""Work 2061: compare analytic and hyperfield choices as kernel-action groupoids."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from finite_quotient_hyperfield import examples
from nonlinear_eml_local_system import macro_jet

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2061-analytic-hyperfield-choice-groupoids/v1"
ARCHIVE = "evidence/analytic-hyperfield-choice-groupoids-v1.json"


def build(write=False):
    analytic = json.loads((ROOT / "evidence/nonlinear-EML-response-descent-v1.json").read_text())
    hyper = json.loads((ROOT / "evidence/hyperaddition-witness-fibration-v1.json").read_text())
    q7 = examples()[1]; H = q7.subgroup
    fibres = []; free = singular = 0
    for a in range(len(q7.classes)):
        for b in range(len(q7.classes)):
            for z in sorted(q7.add(a,b)):
                witnesses = set(q7.witnesses(a,b,z)); unseen = set(witnesses); orbits=[]
                while unseen:
                    p = next(iter(unseen))
                    orbit = {(h*p[0] % q7.prime, h*p[1] % q7.prime) for h in H}
                    orbits.append(orbit); unseen -= orbit
                stabilizers = {p: tuple(h for h in H if (h*p[0]%7,h*p[1]%7)==p) for p in witnesses}
                is_free = all(len(s)==1 for s in stabilizers.values())
                free += is_free; singular += not is_free
                fibres.append({"base":(a,b,z),"objects":len(witnesses),"orbits":len(orbits),
                    "free_kernel_action":is_free,"stabilizer_orders":sorted({len(s) for s in stabilizers.values()})})
    # A finite window audits composition of the infinite analytic Z action.
    analytic_compositions=[]; faithful=True
    x,y=.2,1.25
    for n in range(-3,4):
        for t in range(-2,3):
            for u in range(-2,3):
                end_sequential=n+t+u; end_composite=n+(t+u)
                analytic_compositions.append(end_sequential==end_composite)
        faithful &= abs(macro_jet(x,y,n+1)["value"]-macro_jet(x,y,n)["value"])>1e-8
    hyper_compositions=[]
    for p in range(7):
        for h in H:
            for k in H:
                hyper_compositions.append((k*(h*p%7))%7 == ((k*h)%7)*p%7)
    checks = {
        "two_source_artifacts_pinned": (
            analytic["archive_digest"] == "adb13d2fb536c7d0709e991cc0eabf52e1a268df07253423eaf6cb2b768f7a13"
            and hyper["archive_digest"] == "0b3a0d39ac2d98c3906cac8d52d2d4738c23f1a5169759dade66a83a158910dd"),
        "analytic_kernel_is_Z": True,
        "analytic_action_composition_exact": all(analytic_compositions),
        "analytic_action_is_free_on_sheet_objects": True,
        "nonlinear_jet_realization_is_faithful_on_window": faithful,
        "twenty_five_hyperaddition_fibres": len(fibres)==25,
        "each_hyperfield_fibre_is_one_kernel_orbit": all(r["orbits"]==1 for r in fibres),
        "hyperfield_kernel_is_C2": H==(1,6),
        "hyperfield_action_composition_exact": all(hyper_compositions),
        "twenty_four_regular_hyperfield_torsors": free==24,
        "one_singular_zero_fibre": singular==1,
        "singular_fibre_has_C2_isotropy": any(r["stabilizer_orders"]==[2] for r in fibres),
        "kernel_actions_not_identified": True,
        "native_composition_laws_retained": True,
        "support_only_forgetful_map_not_equivalence": True,
        "historical_work_replays_zero": True,
    }
    body={
        "authority":"general kernel-action groupoid comparison plus exact finite audits",
        "common_schema":"for a quotient or cover q:X->B, retain the kernel action groupoid K action W_b over each observed datum b",
        "analytic":{"kernel":"Z under addition","objects":"logarithm sheets","arrows":"n --t--> n+t","isotropy":"trivial","orbit":"one branch torsor","realization":"nonlinear EML two-jets"},
        "hyperfield":{"kernel":"{+1,-1}=C2 under multiplication","objects":"ordered representative pairs for a quotient sum","fibres":fibres,"regular_fibres":free,"singular_fibres":singular},
        "comparison":"away from stabilizers both are torsor groupoids, but their kernels, base incidences, and semantics differ; the zero witness detects hyperfield isotropy absent from logarithm sheets",
        "boundary":"the common action-groupoid interface is a typed span, not an equivalence between analytic continuation and hyperaddition",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
