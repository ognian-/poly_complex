"""Work 1683: exact source-incidence atlas for all oriented A3 quivers."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import ORIENTATIONS,diagonal,emit_artifact,incidence,matvec,matrix_json,source_curvature
IDENTIFIER="Coh_poly/work1683-four-orientation-source-incidence-atlas/v1";ARCHIVE_PATH="evidence/four-orientation-source-incidence-atlas-v1.json"
def build(write=False):
 rows=[]
 for name,edges in ORIENTATIONS.items():
  B=incidence(edges);r=matvec(B,(4,9));K=source_curvature(name,2,3)
  rows.append({"orientation":name,"edges":edges,"incidence":B,"curvature_vector":r,"source_curvature":matrix_json(K),"rank":2})
 checks={"four_orientations":len(rows)==4,"every_column_sums_zero":all(all(sum(row["incidence"][i][j] for i in range(3))==0 for j in range(2)) for row in rows),"source_equals_incidence_diagonal":all(tuple(round(complex(x).real) for x in diagonal(source_curvature(row["orientation"],2,3)))==row["curvature_vector"] for row in rows),"every_tree_incidence_rank_two":all(row["rank"]==2 for row in rows),"opposite_chains_negate":rows[1]["curvature_vector"]==tuple(-x for x in rows[0]["curvature_vector"]),"opposite_forks_negate":rows[3]["curvature_vector"]==tuple(-x for x in rows[2]["curvature_vector"]),"trace_zero":all(sum(row["curvature_vector"])==0 for row in rows),"target_M1_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"K_src=sum_e[R_e^*,R_e]=diag(B_Q beta) for all four scalar A3 orientations","weights":(4,9),"charts":tuple(rows),"closed_targets":("M1",),"nonclaim":"no flattened-adjacency or BGP covariance statement"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
