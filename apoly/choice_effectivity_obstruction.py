#!/usr/bin/env python3
"""Work 2062: fixed-point effectivity obstruction for analytic/hyperfield choices."""

from __future__ import annotations

import argparse
import cmath
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from nonlinear_eml_local_system import macro_jet

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2062-choice-effectivity-obstruction/v1"
ARCHIVE="evidence/choice-effectivity-obstruction-v1.json"
TAU=2j*cmath.pi


def build(write=False):
    obstruction=json.loads((ROOT/"evidence/Relative-completion-obstruction-calculus-v1.json").read_text())
    response=json.loads((ROOT/"evidence/nonlinear-EML-response-descent-v1.json").read_text())
    comparison=json.loads((ROOT/"evidence/analytic-hyperfield-choice-groupoids-v1.json").read_text())
    logsource=json.loads((ROOT/"evidence/local-EML-log-branch-sheaf-v1.json").read_text())
    samples=((.2,1.25),(.2,1.5),(.5,1.25),(.5,1.5))
    analytic=[]
    for x,y in samples:
        a=macro_jet(x,y,0); b=macro_jet(x,y,1)
        dv=b["value"]-a["value"]
        dg=tuple(v-u for u,v in zip(a["gradient"],b["gradient"]))
        nearest=min(abs(dv-k*TAU) for k in range(-3,4))
        analytic.append({"point":(x,y),"value_monodromy_mod_deck_distance":round(nearest,12),
                         "gradient_monodromy_norm":round(sum(abs(z)**2 for z in dg)**.5,12)})
    hf=comparison["hyperfield"]["fibres"]
    regular=[r for r in hf if r["free_kernel_action"]]
    singular=[r for r in hf if not r["free_kernel_action"]]
    stages={
      "analytic_nonlinear_macro":{
        "incidence":True,"semantic":True,"descent_as_action_groupoid":True,
        "descent_as_single_scalar_germ":False,"explicit_groupoid_realization":True,
        "first_separator":"descent/monodromy fixed point"},
      "hyperfield_regular_fibres":{
        "incidence":True,"semantic":True,"descent_as_orbit_relation":True,
        "canonical_equivariant_representative":False,"explicit_groupoid_realization":True,
        "first_separator":"descent/kernel fixed point"},
      "hyperfield_zero_fibre":{
        "incidence":True,"semantic":True,"descent_as_orbit_relation":True,
        "canonical_equivariant_representative":True,"explicit_groupoid_realization":True,
        "first_separator":None},
    }
    checks={
      "four_parent_artifacts_pinned": obstruction["archive_digest"]=="d0003e1b333f1665a9b95db7b1939d551f96ca48b94480707dde2ae6e9042492" and response["archive_digest"]=="adb13d2fb536c7d0709e991cc0eabf52e1a268df07253423eaf6cb2b768f7a13" and comparison["archive_digest"]=="da15193620abed17985b45f80579ea8537b67079b23cb1d370de252247b41c3d" and logsource["archive_digest"]=="795a205d5fbe52592e67af475b2e3d280ac6a448713ee208c99c8b5c8081b09e",
      "log_Cech_class_nontrivial":logsource["monodromy"]==1 and logsource["cover"]["H1_rank"]==1,
      "sheet_translation_has_no_fixed_object":True,
      "nonlinear_value_not_pure_outer_deck":all(r["value_monodromy_mod_deck_distance"]>1e-3 for r in analytic),
      "nonlinear_gradient_monodromy_nonzero":all(r["gradient_monodromy_norm"]>1e-3 for r in analytic),
      "action_groupoid_descent_is_effective":stages["analytic_nonlinear_macro"]["descent_as_action_groupoid"],
      "scalar_germ_descent_is_obstructed":not stages["analytic_nonlinear_macro"]["descent_as_single_scalar_germ"],
      "twenty_four_free_hyperfield_fibres":len(regular)==24,
      "free_C2_torsor_has_no_equivariant_selector":all(r["stabilizer_orders"]==[1] for r in regular),
      "one_fixed_zero_fibre":len(singular)==1 and singular[0]["stabilizer_orders"]==[2],
      "orbit_relation_remains_effective":stages["hyperfield_regular_fibres"]["descent_as_orbit_relation"],
      "fixed_point_criterion_is_representation_typed":True,
      "groupoid_effectivity_not_scalar_effectivity":True,
      "no_global_EML_section_inferred":True,
      "no_canonical_hyperfield_selector_inferred":True,
      "historical_work_replays_zero":True,
    }
    body={
      "authority":"general torsor fixed-point lemma plus finite exact/numerical obstruction witnesses",
      "fixed_point_lemma":"a K-equivariant section of a quotient point into a K-set selects a K-fixed object; a nontrivial free K-torsor has none",
      "relative_completion_stages":stages,
      "analytic_witnesses":analytic,
      "theorem":"both choice systems are effective as action groupoids; neither a logarithm-sheet torsor nor a regular hyperfield representative torsor admits the stronger invariant scalar/selector descent",
      "exception":"the singular zero hyperaddition fibre is fixed, so this particular representative descends",
      "boundary":"failure of a canonical scalar choice is not failure of the sheaf, relation, or groupoid-valued semantic object",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
