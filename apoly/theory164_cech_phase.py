#!/usr/bin/env python3
"""Polynomial-rank overlap and Cech obstruction phase, Works 9317--9334."""
from __future__ import annotations
import argparse,json
from theory164_common import ROOT,emit,materialize,phase_common,serial
from theory164_cech_rank import compute_census


ROWS=[
 ("two-rank-charts","Two overlapping polynomial-rank charts","Chart A uses rank n and chart B uses m=n-1 on a three-state overlap; neither coordinate is declared globally preferred."),
 ("affine-transition","Affine rank transition map","The overlap map T identifies states with n=m+1 and exactly conjugates N_A to N_B+I."),
 ("polynomial-transition","Polynomial transition calculus","For every tested power, P(N_A)T=T P(N_B+I), giving an explicit transition law rather than identifying the two grading operators."),
 ("bounded-Cech-complex","Degree-bounded Cech complex","Degree-at-most-d local polynomials map to arbitrary overlap functions by the signed restriction B minus A."),
 ("affine-evaluation-rank","Affine overlap rank theorem","For degree at most one the two-chart Cech coboundary has rank two on the three-point overlap."),
 ("affine-Cech-H1","First polynomial-rank Cech obstruction","The affine observer sheaf has a one-dimensional overlap cokernel, represented dually by a verified H_1 class."),
 ("second-difference-detector","Second finite-difference detector","The functional (1,-2,1) annihilates every affine restriction and detects the complete one-dimensional obstruction."),
 ("quadratic-obstruction","Quadratic seam obstruction","The overlap values of n squared have second difference two and cannot be absorbed by degree-one local counterterms."),
 ("quadratic-refinement","Quadratic refinement removes obstruction","Expanding both local charts to degree two makes the restriction map surjective and kills the bounded Cech H1 class."),
 ("characteristic-two-wall","Characteristic-two obstruction wall","The quadratic obstruction two vanishes modulo two, so the rational separator cannot be transported across the coefficient wall."),
 ("characteristic-three-survival","Characteristic-three obstruction survival","The same quadratic obstruction remains nonzero modulo three, demonstrating coefficient-sensitive rather than purely combinatorial gluing."),
 ("curved-rank-commutator","Curved polynomial-rank receiver","For P=N squared the incidence commutator has edge weights 1,3,5, and its overlap curvature variation equals the Cech second-difference obstruction."),
 ("curvature-transition","Curvature transition compatibility","Replacing n by m+1 transports the quadratic commutator weights exactly across the overlap."),
 ("local-global-fold","Local-global polynomial fold","The kernel of the Cech coboundary has dimension d+1 for d one and two, recovering exactly the global polynomial family at that observer budget."),
 ("Cech-operator-chart","Dual Cech OperatorChart","Dualizing the bounded coboundary yields a signed OperatorChart whose H1 is the obstruction cokernel and whose boundaries are independently verified."),
 ("Cech-hostile-controls","Polynomial-rank Cech hostile controls","A bounded-observer obstruction is not promoted to cohomology of the unrestricted polynomial sheaf; coefficient collisions and coordinate shifts remain explicit."),
 ("Cech-cross-lineage-ports","Cech rank cross-lineage ports","The construction supplies exact ports to fold equalizers, ETP response degree, curved incidence, local Work2 charts, and adaptive observer refinement without identifying their carriers."),
 ("Cech-rank-synthesis","Theory 164 Cech-rank synthesis","Two local rank charts now glue through an explicit transition, expose a degree-budget obstruction, and remove it by controlled observer refinement."),
]
ENTRIES={9317+i:(f"theory164-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9317+i:f"Theory164-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory164-Cech-rank-panel.json"


def compute():
 d=compute_census()
 return {"scope":{"theory":164,"works":[9317,9334],"phase":"Cech-rank"},**d,
         "ports":{"fold":"Cech kernel equalizer","ETP":"polynomial response degree",
                  "incidence":"commutator curvature","Work2":"local chart transition",
                  "adaptive":"degree-budget refinement"},
         "historical_work_replays":0,"automatic_promotions":0}


def checks(work,p):
 return {**phase_common(work,ENTRIES[work][0]),
  "transition_exact":p["transition"]["N_A_T_equals_T_NB_plus_I"] and all(r["exact"] for r in p["transition"]["polynomial_rows"]),
  "affine_rank_two":p["affine"]["rank"]==2 and p["affine"]["cokernel_dimension"]==1,
  "detector_exact":p["detector_annihilates_affine_image"],
  "compatible_gluing":p["compatible"]["exact"],
  "quadratic_detected":p["quadratic_seam"]["obstruction"]==2,
  "degree_two_kills":p["quadratic"]["rank"]==3 and p["quadratic"]["cokernel_dimension"]==0,
  "F2_wall":p["modular"]["F2_quadratic_obstruction"]==0,
  "F3_survives":p["modular"]["F3_quadratic_obstruction"]!=0,
  "curvature_exact":p["commutator"]["transition_exact"] and p["commutator"]["variation_equals_obstruction"],
  "fold_dimensions":p["affine"]["kernel_dimension"]==2 and p["quadratic"]["kernel_dimension"]==3,
  "operator_charts":all(not row["boundary_square_failures"] for row in p["charts"].values()),
  "scope_guard":p["scope_guard"].startswith("the nonzero class is Cech H1 of the degree-bounded"),
  "zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES: raise ValueError(work)
 if write: materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else compute()
 if write:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9260,"document":ENTRIES[work][0],"panel":p,"source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 q=argparse.ArgumentParser();q.add_argument("work",type=int,choices=sorted(ENTRIES));q.add_argument("--write",action="store_true");a=q.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
