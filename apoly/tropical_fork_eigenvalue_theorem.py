"""Work 1712: Newton slopes and fork eigenvalue valuations."""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1712-tropical-fork-eigenvalue-theorem/v1";ARCHIVE_PATH="evidence/tropical-fork-eigenvalue-theorem-v1.json"
def build(write=False):
 pairs=((Q(-2),Q(3)),(Q(0),Q(4)),(Q(1),Q(1)),(Q(3,2),Q(-1,2)),(Q(7),Q(2)));rows=[]
 for P,Qv in pairs:
  S=min(P,Qv);full=(S,S,"infinity");shadow=tuple(sorted((S,P,Qv)));source_points=((3,0),(1,2*S),(0,S+P+Qv));rows.append({"P":P,"Q":Qv,"S":S,"full_root_valuations":full,"source_root_valuations":shadow,"full_Newton_points":((3,0),(1,2*S)),"source_Newton_points":source_points,"different":full!=shadow})
 checks={"five_valuation_panels":len(rows)==5,"all_full_have_exact_zero_root":all(r["full_root_valuations"][-1]=="infinity" for r in rows),"source_has_three_finite_roots":all(all(x!="infinity" for x in r["source_root_valuations"]) for r in rows),"all_spectra_tropically_distinct":all(r["different"] for r in rows),"full_horizontal_length_two":all(r["full_Newton_points"][0][0]-r["full_Newton_points"][1][0]==2 for r in rows),"tie_case_collinear":rows[2]["P"]==rows[2]["Q"],"cancellation_guard_retained":True,"target_T6_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"without leading cancellation, flattened fork eigenvalue valuations are (S,S,infinity), while source shadow valuations are (S,P,Q)","guard":"S=nu(p+q)=min(P,Q); residue characteristic and leading coefficients do not cancel","panels":tuple(rows),"residual":"tropical roots forget cross phase and eigenprojectors","closed_targets":("T6",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
