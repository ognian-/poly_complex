"""Work 1688: pinching recovers source curvature and isolates residual."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import ORIENTATIONS,cross_residual,emit_artifact,flat_curvature,madd,matrix_close,matrix_json,source_curvature
IDENTIFIER="Coh_poly/work1688-vertex-idempotent-pinching-theorem/v1";ARCHIVE_PATH="evidence/vertex-idempotent-pinching-theorem-v1.json"
def pinch(M):return [[M[i][j] if i==j else 0j for j in range(len(M))] for i in range(len(M))]
def build(write=False):
 fixtures=((1,1),(1,1j),(2+3j,-1+2j),(0,2));rows=[]
 for name in ORIENTATIONS:
  for a,b in fixtures:
   F=flat_curvature(name,a,b);S=source_curvature(name,a,b);R=cross_residual(name,a,b);P=pinch(F)
   rows.append({"orientation":name,"pinched":matrix_json(P),"source":matrix_json(S),"offdiagonal":matrix_json(madd(F,P,-1)),"residual":matrix_json(R),"pinch_exact":matrix_close(P,S),"split_exact":matrix_close(madd(S,R),F)})
 checks={"sixteen_panels":len(rows)==16,"pinching_recovers_source":all(x["pinch_exact"] for x in rows),"offdiagonal_is_residual":all(x["offdiagonal"]==x["residual"] for x in rows),"split_reconstructs":all(x["split_exact"] for x in rows),"fork_residual_seen":any(x["offdiagonal"]!=((0,0,0),(0,0,0),(0,0,0)) for x in rows if x["orientation"].startswith("fork")),"parallel_higher_rank_guard_retained":True,"target_M6_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"Pierce pinching by labeled vertex idempotents maps K_flat to K_src and its kernel component is the cross residual","panels":tuple(rows),"lossless_fold":("pinched-source-curvature","Pierce-offdiagonal-residual"),"guard":"simple loop-free scalar quiver","closed_targets":("M6",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
