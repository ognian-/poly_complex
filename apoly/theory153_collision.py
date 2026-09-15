#!/usr/bin/env python3
"""Three-point collision/fusion client, Works 7275--7296."""
from __future__ import annotations
import argparse,json
from theory153_common import ROOT,emit,materialize,phase_common,serial
from theory153_exact import collision_panel

ROWS=[
 ("three-point-carrier","Three-point collision carrier","The collision laboratory retains an ordered three-point configuration, its pairwise diagonals, the unordered braid quotient, and the total diagonal as different strata."),
 ("partition-lattice","Three-point partition lattice","Five set partitions encode the disjoint stratum, three pairwise collisions, and total collision with twelve comparable pairs."),
 ("collision-divisors","Three pairwise collision divisors","The partitions 12|3, 13|2, and 1|23 remain distinct marked divisors before they meet the total diagonal."),
 ("collision-chains","Maximal collision chains","There are three rank-two chains from the disjoint partition through a pairwise collision to total collision."),
 ("associahedral-orders","Associahedral collision orders","The two adjacent fusion orders (12)3 and 1(23) share endpoints but retain different intermediate faces and a coherence cell between them."),
 ("B3-monodromy","B3 collision monodromy","Loops exchanging adjacent points generate B3; their length-three relation is a homotopy between two collision histories, not equality of paths."),
 ("permutation-quotient","Permutation quotient of collision histories","Forgetting pure braid history sends B3 to S3 and loses the full twist while preserving endpoint permutations."),
 ("Coxeter-order-three","A2 Coxeter collision shadow","The product of the two root reflections has order three on the A2 lattice."),
 ("braid-higher-cell","Braid higher cell","A rank-two coherence cell attaches to the two length-three edge paths and records their common endpoint without erasing either history."),
 ("full-twist-residual","Full-twist residual","The central pure braid is invisible to the S3 endpoint receiver but acts by q cubed in the Hecke/Burau receiver."),
 ("Ran-disjoint-product","Ran disjoint external product","On the complement of diagonals, factorization supplies an external product indexed by disjoint point sets."),
 ("diagonal-specialization","Diagonal specialization","Moving from the disjoint locus to a diagonal is a directed specialization with retained normal or branch information."),
 ("fusion-source","Source-pinned collision fusion","The factorization source supplies the categorical fusion structure; the native partition join is only its incidence shadow."),
 ("collision-base-change","Collision base-change square","Restriction, external product, diagonal pullback, and fusion form a requested Beck--Chevalley square whose categorical invertibility remains source-guarded."),
 ("nearby-extension-triangle","Nearby extension triangle","The Iwahori source's distinguished triangle exhibits a categorical extension over the simple collision chart before Frobenius trace."),
 ("collision-trace-shadow","Collision trace shadow","Alternating trace maps the extension triangle to the Hecke quadratic coefficient q and the lower term q-1."),
 ("branch-orientation","Collision branch and orientation","A diagonal normal direction and braid orientation are stored separately; reversing a loop need not preserve monodromy even when incidence is unchanged."),
 ("relative-codimension","Relative collision codimension","Partition rank, geometric codimension, Coxeter length, categorical degree, and Hecke degree are independent relative dimensions on the same attachment."),
 ("rank-skipping-incidence","Rank-skipping collision incidence","The braid coherence cell may attach to edge histories while inducing a degree-zero Hecke equality and a higher categorical associator."),
 ("collision-residual-signature","Collision residual signature","A useful residual records divisor support, forgotten pure braid, extension kernel, coefficient response, base-change debt, and authority."),
 ("collision-fusion-theorem","Theory 153 collision-fusion theorem","Partition incidence, B3 histories, A2 reflections, Hecke monodromy, and sourced fusion occupy compatible but nonidentical fibres linked by explicit loss maps."),
 ("collision-scope-stop","Collision scope stop","The finite carrier does not prove nearby-cycle base change, categorical braid coherence, or a general factorization theorem."),
]
ENTRIES={7275+i:(f"theory153-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)};SLUGS={7275+i:f"Theory153-{s}" for i,(s,_,_) in enumerate(ROWS)};PANEL=ROOT/"theory153-collision-panel.json"
def compute():return {"collision":collision_panel(),"historical_work_replays":0}
def checks(work,d):
 c=d["collision"]
 return {**phase_common(work,ENTRIES[work][0]),"partitions5":c["partition_count"]==5,"order12":len(c["order_pairs"])==12,
  "chains3":len(c["maximal_collision_chains"])==3,"divisors3":c["three_pairwise_divisors"],
  "shared_total":c["two_adjacent_orders_share_total_collision"],"coxeter3":c["A2_coxeter_order_three"],
  "braid_closes":c["braid_six_edge_boundary_closes"],"no_replay":d["historical_work_replays"]==0}
def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
 r=emit(work,SLUGS[work],d,checks(work,d),write=write)
 if r["failures"]:raise SystemExit(r)
 return r
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
