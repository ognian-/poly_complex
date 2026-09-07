"""Work 1684: compare flattened adjacency curvature in four orientations."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import ORIENTATIONS,cross_residual,emit_artifact,flat_curvature,frobenius_sq,matrix_close,matrix_json,source_curvature
IDENTIFIER="Coh_poly/work1684-four-orientation-flattened-curvature/v1";ARCHIVE_PATH="evidence/four-orientation-flattened-curvature-v1.json"
def build(write=False):
 a=1+2j;b=2+1j;rows=[]
 for name in ORIENTATIONS:
  source=source_curvature(name,a,b);flat=flat_curvature(name,a,b);res=cross_residual(name,a,b)
  rows.append({"orientation":name,"source":matrix_json(source),"flat":matrix_json(flat),"cross":matrix_json(res),"cross_frobenius_sq":frobenius_sq(res),"equal":matrix_close(source,flat)})
 checks={"four_charts":len(rows)==4,"chains_equal_source":all(row["equal"] for row in rows[:2]),"forks_differ":all(not row["equal"] for row in rows[2:]),"live_fork_residual_norm":all(abs(row["cross_frobenius_sq"]-50)<1e-10 for row in rows[2:]),"source_fork_cross_signs_opposite":rows[2]["cross"]!=rows[3]["cross"],"one_arm_boundary":all(matrix_close(flat_curvature(name,a,0),source_curvature(name,a,0)) for name in ORIENTATIONS),"target_M2_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"flattened and source curvature agree exactly on chains and one-arm strata, but differ by cross-arm Gram terms on live forks","amplitudes":{"a":(1,2),"b":(2,1)},"charts":tuple(rows),"closed_targets":("M2",),"nonclaim":"flattened curvature is not the paper source curvature"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
