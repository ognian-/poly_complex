#!/usr/bin/env python3
"""Extension-sensitive quiver/BGP client, Works 7253--7274."""
from __future__ import annotations
import argparse,json
from theory153_common import ROOT,emit,materialize,phase_common,serial
from theory153_exact import quiver_panel

ROWS=[
 ("A2-quiver-client","One-arrow A2 quiver client","The finite extension laboratory is the quiver 1 to 2 with representations M_a=(k mapped to k by a). Its rank stratification is exact and transparent."),
 ("simple-projective-sequence","Simple and projective objects","The indecomposable middle object P1 realizes 0 to S2 to P1 to S1 to 0 for the chosen orientation."),
 ("Ext1-dimension","Native Ext1 dimension","The hereditary Euler form and Hom calculation give dim Ext1(S1,S2)=1."),
 ("split-nonsplit-classification","Split and nonsplit extension classification","M_0 is S1 plus S2, while every M_a with nonzero a is isomorphic to P1. The parameter line has two orbit types."),
 ("K0-extension-loss","K0 extension-loss kernel","M_0 and M_1 both have class [S1]+[S2], so K0 cannot reconstruct whether the extension splits."),
 ("trace-extension-loss","Trace extension-loss kernel","Every additive trace through K0 likewise identifies the two middle objects; this is a receiver loss, not categorical equivalence."),
 ("endomorphism-detector","Endomorphism-algebra detector","The split middle object has two-dimensional endomorphism algebra, while the nonsplit middle object has dimension one."),
 ("orbit-stratification","Extension-orbit stratification","The nonzero extension parameters form one open orbit and the split extension is the closed rank-zero orbit."),
 ("extension-degeneration","Extension degeneration","The family a tending to zero specializes a nonsplit object to the split object, so specialization changes isomorphism type while preserving K0."),
 ("kernel-cokernel-response","Kernel--cokernel response","Both kernel and cokernel jump from zero to dimension one at a=0; their paired jump is the exact wall residual."),
 ("underived-BGP","Underived BGP reflection","Reflection at the sink uses the kernel of the arrow. It sends the generic rank-one map to dimension vector (1,0)."),
 ("BGP-surjectivity-guard","BGP surjectivity guard","The simple dimension-vector formula requires the incoming map to be surjective; this guard holds off the collision wall and fails at a=0."),
 ("underived-wall-failure","Underived reflection wall failure","At a=0 the kernel has dimension one, so the underived output has dimension (1,1), not the K0-reflected dimension (1,0)."),
 ("derived-BGP-repair","Source-pinned derived BGP repair","The appropriate derived reflection is an equivalence and retains the wall correction in cohomological degree rather than discarding the cokernel."),
 ("K0-root-reflection","K0 root reflection","On the Grothendieck group the two source/sink mutations induce the standard integral A2 reflection matrices."),
 ("K0-braid","K0 braid relation","The two integral reflection matrices square to the identity and obey r1 r2 r1=r2 r1 r2."),
 ("Kahler-moment-chart","Kahler moment-map chart","For one-dimensional spaces the positive moment equation is |a| squared=lambda. With lambda positive, it lies wholly in the surjective stratum."),
 ("stable-open-excludes-wall","Stable open excludes the collision wall","The split point a=0 is absent from the positive Kahler quotient chart, explaining why the sourced metric reflection theorem does not cross this wall for free."),
 ("Kahler-BGP-source","Source-pinned Kahler BGP invariance","The categorical Kahler source identifies the two stable quotients via kernel/image Grassmannian data and a short exact sequence under its stated positivity assumptions."),
 ("extension-residual-signature","Extension wall residual signature","The wall is stored by support a=0, kernel jump one, cokernel jump one, unchanged K0 class, changed endomorphism dimension, and missing derived correction."),
 ("extension-receiver-theorem","Theory 153 extension-receiver theorem","K0 and trace are blind to the split/nonsplit collision, endomorphisms detect it, and derived BGP supplies the correctly typed candidate repair."),
 ("extension-scope-stop","Extension scope stop","The native one-arrow laboratory does not construct the full derived reflection functor, perverse nearby cycles, or an equivalence with the Hecke deformation."),
]
ENTRIES={7253+i:(f"theory153-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)};SLUGS={7253+i:f"Theory153-{s}" for i,(s,_,_) in enumerate(ROWS)};PANEL=ROOT/"theory153-extension-panel.json"
def compute():return {"quiver":quiver_panel(),"historical_work_replays":0}
def checks(work,d):
 q=d["quiver"];x=q["extension"];b=q["BGP_sink"]
 return {**phase_common(work,ENTRIES[work][0]),"four_samples":len(q["family"])==4,"Ext1_one":x["Ext1_dimension"]==1,
  "same_K0":x["same_K0"],"endomorphism_separates":x["split_middle_end_dimension"]==2 and x["nonsplit_middle_end_dimension"]==1,
  "generic_exact":b["generic_kernel_dimension"]==b["generic_cokernel_dimension"]==0,
  "wall_jump":b["wall_kernel_dimension"]==b["wall_cokernel_dimension"]==b["wall_correction_rank"]==1,
  "underived_differs":b["derived_K0_image"]!=b["underived_wall_image"],"root_braid":all(q["root_reflections"].values()),
  "stable_excludes":not q["stable_metric_chart"]["collision_a0_admissible"],"no_replay":d["historical_work_replays"]==0}
def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
 r=emit(work,SLUGS[work],d,checks(work,d),write=write)
 if r["failures"]:raise SystemExit(r)
 return r
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
