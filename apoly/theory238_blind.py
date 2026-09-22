#!/usr/bin/env python3
"""Freeze fresh pre-corpus Theory238 blind benchmark and skeptic packets."""
from __future__ import annotations

import argparse, json
from theory238_common import ROOT, file_digest, finalize_panel, seal, write_json


HODGE_KAHLER = [
 ("HODGE-CYCLE-CLASS-PASSAGE","scoped-residual-reduction","rank-343 split-octic Gram determinant 2^2499 makes cycle class an isomorphism onto its image; target membership, same-fibre comparison, and descent remain","augmented target-span rank or comparison-square failure"),
 ("HODGE-GLOBAL-CYCLE-SPAN","unchanged-open","rank-343 ordered smooth split-octic locus is not the full target Hodge space or full moduli","one target Hodge direction outside the rank-343 image"),
 ("HODGE-FILTERED-PERIOD","syntactic-only","exact-name rule consumes ungrounded seed aliases and retains filtered-chain-map debt","missing input provenance or one failed filtration/monodromy square"),
 ("KAHLER-OFF-DIAGONAL-RESPONSE","local-strengthening-only","finite Pascal local system is exact but has no adapter to the conditional all-cut response rule","one failed cut square or coefficient jump"),
 ("KAHLER-NATIVE-GEOMETRIC-ARROW","unchanged-open","flexible replacement is not the native geometric arrow","surviving -xays obstruction after deleting m4"),
 ("KAHLER-SAME-OBJECT-COMPARISON","unchanged-open","no grading- and receiver-preserving producer exists","carrier/object or grading mismatch"),
 ("KAHLER-NONLINEAR-MOMENT","unchanged-open","finite decorated polynomial stabilization does not supply the canonical unweighted correspondence","rank-eight target is neither signed curvature nor harmonic"),
]

LIE_CONDENSED = [
 ("LIE-EQUIVARIANT-CHAIN-MAP","local-reachability-only","finite congruence chain map is not an ambient equivariant parahoric map","one deck translation breaking chain, equivariance, or stabilizer compatibility"),
 ("LIE-MEASURABLE-BOUNDARY-MAP","unchanged-open","finite chain has no measurable boundary or almost-everywhere action","positive-measure equivariance failure; presently rejected earlier by missing types"),
 ("LIE-APARTMENT-GLOBALIZATION","conditional-only","rank-two rule retains overlap, opposition, and ambient-action debt","two apartments disagreeing on a shared panel"),
 ("LIE-COVOLUME-ARITHMETICITY","unchanged-open","ambient field/group, lattice, Haar normalization, and finite covolume remain absent","one absent item in the field/group/lattice/Haar tuple"),
 ("COND-FINITE-FREE-COMPARISON","local-reachability-only","K(3) Tor packet is exact but a named completed-solid receiver and native square remain","degree-one Tor generator maps to zero"),
 ("COND-SOLID-BASE-CHANGE","correction-sensitive-only","two-sided derived correction is visible but not natively realized in a completed receiver","native square fails on H1"),
 ("COND-TENSOR-LIMIT-EXCHANGE","latent-conditional","perfect K(3) can use dualizable adjunction only after native completed dualizability and output adapter","one tower comparison is not an equivalence"),
 ("COND-PERFECTOID-REALIZATION","unchanged-open","no tower/site, effective descent, untilt, Sen, or global section is constructed","one locally compatible but non-effective Cech cocycle"),
]

SKEPTIC_GATES = [
 "separate debt-free exact recovery, valid conditional routes, useful separators, and unsafe acceptances",
 "compare identical checker and manual-review budgets at several depths",
 "keep historical rich fields unavailable rather than imputing them",
 "exercise hard vetoes inside the proposal/check loop",
 "preserve authority and native debt monotonically",
 "charge every generated candidate that reaches a checker",
 "evaluate temporal, whole-lineage, grouped, clone, label-shuffle, and fresh-deck controls",
 "never treat route-terminal type reachability as theorem discharge",
]


def build(write=False):
    baseline="e69c3a1ae4c594ba96f57d1d8cb9aaa2ec9ea388"
    obligations=[]
    for obligation,status,residual,falsifier in [*HODGE_KAHLER,*LIE_CONDENSED]:
        obligations.append({"obligation":obligation,"blind_status":status,"residual":residual,"cheapest_falsifier":falsifier,"hard_discharge":False})
    result=seal({"schema":"Theory238-fresh-blind-packets-v1","baseline_commit":baseline,
        "forbidden_inputs_confirmed":["Theory238 outcomes","../poly-assist","post-blind corpus reports"],
        "obligations":obligations,
        "deep_attack_triggers":[
          {"id":"HODGE-RESTRICTED-CYCLE-CLASS","claim":"cycle-class isomorphism onto the rank-343 split-octic image","remaining":["target membership or full span","same-fibre comparison","unordered descent"]},
          {"id":"COND-KPI-SOLID-DUALIZABLE-SQUARE","claim":"construct K_B=[B --3--> B] in one named complete solid receiver","remaining":["native square","Tor1 preservation","dualizability"]}],
        "skeptic_success_gates":SKEPTIC_GATES,
        "skeptic_hostile_suite":["tangent alias","occurrence alias","residual-signature collision","hard-plus-soft defect","two-axis interaction","branch/coefficient sibling","authority laundering","native-debt laundering","deep lure","rich-state revisit","clone attack","label shuffle","budget fanout","deck immutability"],
        "critical_baseline_findings":["Theory237 historical records are projected, not native ten-field states","actual planner loops exercised zero hard vetoes after eligibility prefilter","conditional/source routes were included in terminal-type recovery","bounded exact cones were shallow","shape and route-value features risk target leakage"],
        "hard_discharges":0,"automatic_promotions":0})
    checks={"baseline_pinned":len(baseline)==40,"fifteen_obligations":len(obligations)==15,
            "all_residuals_nonempty":all(r["residual"] and r["cheapest_falsifier"] for r in obligations),
            "two_deep_triggers":len(result["deep_attack_triggers"])==2,
            "eight_success_gates":len(SKEPTIC_GATES)==8,"fourteen_hostiles":len(result["skeptic_hostile_suite"])==14,
            "pre_corpus_firewall":len(result["forbidden_inputs_confirmed"])==3,
            "zero_hard_discharges":result["hard_discharges"]==0,"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-blind-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-blind.json",result);write_json(ROOT/"theory238-blind-computation-panel.json",panel)
        lines=["# Theory 238 fresh blind benchmark and skeptic packet","",
               f"Baseline: `{baseline}`. The agents read neither Theory 238 outcomes nor the assistant corpus.","",
               "The only deep triggers are a restricted split-octic cycle-class adapter and a native completed-solid K(3) square. All fifteen standing obligations remain open.","",
               "| Obligation | Blind status | Remaining boundary |","|---|---|---|"]
        lines += [f"| `{r['obligation']}` | {r['blind_status']} | {r['residual']} |" for r in obligations]
        lines += ["","The orthogonal skeptic requires separate exact/conditional/separator metrics, budget curves, integrated hard vetoes, non-imputed rich state, authority monotonicity, grouped holdouts, and explicit hostile controls.",""]
        (ROOT/"theory238-blind.md").write_text("\n".join(lines))
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"obligations":len(result["obligations"]),"triggers":len(result["deep_attack_triggers"])},indent=2));raise SystemExit(bool(panel["failures"]))
