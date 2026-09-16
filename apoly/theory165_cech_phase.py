#!/usr/bin/env python3
"""Three-chart nonlinear descent, Works 9409--9428."""
from __future__ import annotations
import argparse,json
from theory165_common import ROOT,emit,materialize,phase_common,serial
from theory165_cech import full_panel


ROWS=[
 ("three-rank-charts","Three overlapping rank charts","The finite cover carries coordinates x=t, y=t/(t+1), and z=1/t on a common four-point triple overlap, with no coordinate declared globally preferred."),
 ("Mobius-transition-cocycle","Mobius transition cocycle","The three rational coordinate changes compose exactly on every overlap point and retain their poles as domain exclusions."),
 ("triple-overlap-Cech","Full triple-overlap Cech complex","Local bounded observers, unrestricted pair values, and triple values form a three-term Cech cochain complex rather than only a pairwise equalizer."),
 ("Cech-square-zero","Cech square-zero law","The ordered pair signs give delta1 delta0 equals zero exactly for every polynomial degree budget."),
 ("Jacobian-transition","Jacobian transition cocycle","First derivatives of the nonlinear chart transitions satisfy the exact chain rule across the triple overlap."),
 ("Hessian-transition","Hessian transition cocycle","Second derivatives satisfy the inhomogeneous Hessian chain rule, retaining the first genuinely nonlinear transition term."),
 ("constant-budget-cohomology","Constant-budget Cech cohomology","Degree-zero local observers have H0 rank one, H1 rank six, and H2 zero in the full-overlap receiver."),
 ("affine-budget-H1","Affine three-chart obstruction","Degree-one local observers reduce the obstruction to a three-dimensional H1 while retaining a one-dimensional global section space."),
 ("affine-obstruction-basis","Affine obstruction representatives","Exact rational column reduction supplies three independent pairwise seam classes modulo local affine observers."),
 ("quadratic-three-chart-refinement","Quadratic three-chart refinement","Degree-two local observers make delta0 rank eight and kill all H1 without changing the triple-overlap differential."),
 ("triple-H2-vanishing","Triple H2 vanishing","The pair-to-triple map is surjective, so the constructed bounded receiver has no H2 class despite its nontrivial affine H1."),
 ("degree-budget-filtration","Degree-budget obstruction filtration","The H1 ranks six, three, zero, zero for budgets zero through three give a strict refinement filtration rather than one permanent obstruction."),
 ("pullback-curvature-covariance","Pullback curvature covariance","The x-squared commutator weights agree in all three charts when the observable itself is pulled back through the nonlinear transitions."),
 ("same-formula-coordinate-artifact","Same-formula coordinate artifact","Applying the untransported square formula separately to x, y, and z gives different edge weights, proving that formula names do not define intrinsic curvature."),
 ("curvature-second-difference","Intrinsic rank-curvature profile","The transported x-squared edge weights are 3,5,7 and have constant first variation two across the path."),
 ("coefficient-domain-wall","Nonlinear coefficient-domain wall","The transition denominators exclude characteristics two, three, and five on this chart, while good primes seven, eleven, and thirteen preserve the rational ranks."),
 ("three-chart-OperatorChart","Three-chart signed OperatorChart","Dualizing the Cech complex gives verified signed degree-two-to-zero OperatorCharts for affine and quadratic budgets."),
 ("relative-rank-sheaf-reading","Relative-rank sheaf reading","Object-per-dimension now assigns local observers, pair discrepancies, and triple coherence to relative degrees while retaining the degree budget as part of the sheaf."),
 ("intrinsic-curvature-verdict","Intrinsic-curvature verdict","Curvature is intrinsic only as a transported observable in the charted receiver; the raw polynomial P(N) remains coordinate-relative."),
 ("three-chart-synthesis","Theory 165 three-chart synthesis","Nonlinear transitions, Jacobian and Hessian cocycles, bounded Cech H1, refinement, coefficient walls, and pullback-covariant curvature form the first full triple-overlap relative-rank client."),
]
ENTRIES={9409+i:(f"theory165-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9409+i:f"Theory165-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory165-three-chart-panel.json"


def compute():
 p=full_panel();return {"scope":{"theory":165,"works":[9409,9428],"phase":"three-chart-descent","receiver":"finite rational bounded observer presheaf"},**p,"unrestricted_sheaf_claimed":False,"historical_work_replays":0,"automatic_promotions":0}


def checks(work,p):
 packets={x["degree_budget"]:x for x in p["packets"]}
 return {**phase_common(work,ENTRIES[work][0]),"all_d2":all(x["square_zero"] for x in packets.values()),
  "coordinate_cocycle":p["transitions"]["coordinate_cocycle"],"Jacobian":p["transitions"]["Jacobian_cocycle"],"Hessian":p["transitions"]["Hessian_cocycle"],
  "constant_H1_six":packets[0]["cohomology"]=={"H0":1,"H1":6,"H2":0},
  "affine_H1_three":packets[1]["cohomology"]=={"H0":1,"H1":3,"H2":0},
  "quadratic_exact":packets[2]["cohomology"]=={"H0":1,"H1":0,"H2":0},
  "pullback_covariant":p["curvature"]["pullback_covariant"],"coordinate_artifact":p["curvature"]["same_formula_not_covariant"],
  "variation_two":tuple(p["curvature"]["x_weight_first_differences"])==(2,2),
  "good_primes":all(x["all_good_preserve_rank"] for x in p["coefficients"]),
  "domain_wall":all(tuple(x["excluded_primes"])==(2,3,5) for x in p["coefficients"]),
  "operator_charts":all(not x["boundary_square_failures"] for x in p["operator_charts"].values()),
  "bounded_scope":not p["unrestricted_sheaf_claimed"],"zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else compute()
 if write:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9380,"document":ENTRIES[work][0],"panel":p,"source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 q=argparse.ArgumentParser();q.add_argument("work",type=int,choices=sorted(ENTRIES));q.add_argument("--write",action="store_true");a=q.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
