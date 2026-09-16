#!/usr/bin/env python3
"""Nodal specialization and vanishing-cycle client, Works 9429--9444."""
from __future__ import annotations
import argparse,json
from theory165_common import ROOT,emit,materialize,phase_common,serial
from theory165_nearby import full_panel


ROWS=[
 ("nodal-family-client","Explicit nodal family client","The local family xy=t is represented by generic annulus, special crossing, normalization branches, specialization, and authority fields rather than by an endpoint quotient alone."),
 ("generic-fibre-retraction","Generic-fibre circle retraction","For nonzero t the local Milnor fibre is an annulus and retracts to a circle with reduced H1 of rank one."),
 ("special-fibre-contraction","Special-fibre local contraction","The local special cross is contractible while its normalization retains two addressed branches over the node."),
 ("normalization-interval-boundary","Normalization interval boundary","An oriented connector e from a to b has cellular boundary b-a, realizing the branch difference as an exact relative boundary."),
 ("nodal-pushforward-kernel","Nodal pushforward kernel","Endpoint identification sends both normalization branches to the node and kills the signed branch difference."),
 ("relative-interval-class","Relative interval fundamental class","The relative group H1(I,partial I) is rank one and its connecting map sends the fundamental class to b-a."),
 ("quotient-circle-class","Endpoint quotient circle class","The quotient I/partial I is a circle and sends the relative interval generator to its loop generator."),
 ("branch-variation-isomorphism","Branch--variation isomorphism","The local vanishing loop maps isomorphically to reduced H0 of the two normalization branches, with orientation retained."),
 ("specialization-kernel","Specialization-kernel computation","Specialization from generic circle homology to the contractible special fibre has rank-one kernel, the local vanishing-cycle receiver."),
 ("specialization-cone","Specialization mapping cone","The exact cellular cone of C(S1) to C(point) has one shifted top homology class and verified square-zero boundary."),
 ("local-monodromy","Local nodal monodromy","Monodromy fixes the one-dimensional local vanishing homology and has logarithm zero on that line; no global-curve action is inferred."),
 ("branch-swap-equivariance","Branch-swap equivariance","Exchanging normalization branches reverses both the branch difference and vanishing-loop orientation, making the variation map sign-equivariant."),
 ("Gersten-variation-comparison","Gersten--variation comparison","The degree-zero divisor [a]-[b] agrees up to orientation with the relative boundary and hence with the local vanishing generator through variation."),
 ("nodal-metric-collapse","Nodal metric collapse","The symmetric core circle has induced length scale proportional to sqrt(2 abs(t)) and collapses at the node without serving as the topological proof."),
 ("nearby-scope-firewall","Nearby-cycle scope firewall","The finite local chain comparison does not construct the derived nearby-sheaf functor, mixed Hodge structure, motivic regulator, or global semistable family."),
 ("nodal-specialization-synthesis","Theory 165 nodal-specialization synthesis","The earlier quotient-loop candidate is promoted to an explicit local specialization model whose vanishing cycle, normalization difference, relative boundary, monodromy, and sign action commute."),
]
ENTRIES={9429+i:(f"theory165-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9429+i:f"Theory165-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory165-nodal-specialization-panel.json"


def compute():return {"scope":{"theory":165,"works":[9429,9444],"phase":"nodal-specialization","model":"local finite cellular xy=t"},**full_panel(),"historical_work_replays":0,"automatic_promotions":0}


def checks(work,p):
 return {**phase_common(work,ENTRIES[work][0]),"generic_circle":p["generic_fibre"]["reduced_homology"]["H1"]==1,
  "special_contractible":p["special_fibre"]["reduced_homology"]=={"H0":0,"H1":0},
  "relative_boundary":p["normalization"]["difference_is_interval_boundary"],"pushforward_kernel":p["node_pushforward"]["kills_difference"],
  "variation_iso":p["variation"]["isomorphism"],"vanishing_rank_one":p["specialization"]["vanishing_cycle_rank"]==1,
  "monodromy_scope":p["monodromy"]["identity"] and not p["monodromy"]["global_Dehn_twist_claimed"],
  "orientation":p["orientation"]["equivariant"],"Gersten_boundary":p["Gersten"]["identified_with_relative_boundary"],
  "all_charts":all(not x["boundary_square_failures"] for x in p["operator_charts"].values()),
  "metric_not_proof":not p["metric"]["used_as_topological_proof"],"derived_scope":not any(p["derived_scope"].values()),
  "no_regulator":not p["Gersten"]["regulator_constructed"],"zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else compute()
 if write:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9380,"document":ENTRIES[work][0],"panel":p,"source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 q=argparse.ArgumentParser();q.add_argument("work",type=int,choices=sorted(ENTRIES));q.add_argument("--write",action="store_true");a=q.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
