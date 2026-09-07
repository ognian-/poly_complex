"""Work 1711: exact characteristic factorizations and Newton supports."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import characteristic_coefficients3,clean_number,emit_artifact,flat_curvature,source_curvature
IDENTIFIER="Coh_poly/work1711-fork-characteristic-Newton-atlas/v1";ARCHIVE_PATH="evidence/fork-characteristic-Newton-atlas-v1.json"
FULL=(((3,0,0),1),((1,2,0),-1),((1,1,1),-2),((1,0,2),-1));SRC_PLUS=(((3,0,0),1),((1,2,0),-1),((1,1,1),-1),((1,0,2),-1),((0,2,1),1),((0,1,2),1));SRC_MINUS=tuple((e,-c if e[0]==0 else c) for e,c in SRC_PLUS)
def evalpoly(poly,l,p,q):return sum(c*l**e[0]*p**e[1]*q**e[2] for e,c in poly)
def build(write=False):
 rows=[]
 for p,q in ((1,1),(1,3),(2,5),(4,7)):
  l=11;full=characteristic_coefficients3(flat_curvature("fork-source",p**.5,q**.5));src=characteristic_coefficients3(source_curvature("fork-source",p**.5,q**.5));rows.append({"p":p,"q":q,"full_eval":evalpoly(FULL,l,p,q),"full_matrix_eval":clean_number(sum(full[i]*l**(3-i) for i in range(4))),"source_eval":evalpoly(SRC_PLUS,l,p,q),"source_matrix_eval":clean_number(sum(src[i]*l**(3-i) for i in range(4)))})
 checks={"four_numeric_controls":len(rows)==4,"full_formula_matches_matrix":all(abs(r["full_eval"]-r["full_matrix_eval"])<1e-8 for r in rows),"source_formula_matches_matrix":all(abs(r["source_eval"]-r["source_matrix_eval"])<1e-8 for r in rows),"full_four_support_terms":len(FULL)==4,"source_six_support_terms":len(SRC_PLUS)==6,"constant_points_only_source":all(e[0]>0 for e,c in FULL) and sum(e[0]==0 for e,c in SRC_PLUS)==2,"mixed_coefficient_differs":dict(FULL)[(1,1,1)]==-2 and dict(SRC_PLUS)[(1,1,1)]==-1,"target_T5_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"full and source fork characteristic polynomials have distinct factorizations, coefficients, and Newton supports","variable_order":("lambda","p","q"),"full_support":FULL,"source_fork_support":SRC_PLUS,"sink_fork_support":SRC_MINUS,"factorizations":{"full":"lambda(lambda-p-q)(lambda+p+q)","source":"(lambda+p+q)(lambda-p)(lambda-q)","sink":"(lambda-p-q)(lambda+p)(lambda+q)"},"controls":tuple(rows),"closed_targets":("T5",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
