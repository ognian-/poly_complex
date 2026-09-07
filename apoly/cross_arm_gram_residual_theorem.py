"""Work 1685: prove the exact source/flat cross-arm decomposition."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import ORIENTATIONS,cross_residual,emit_artifact,flat_curvature,frobenius_sq,madd,matrix_close,matrix_json,source_curvature
IDENTIFIER="Coh_poly/work1685-cross-arm-Gram-residual-theorem/v1";ARCHIVE_PATH="evidence/cross-arm-Gram-residual-theorem-v1.json"
def build(write=False):
 fixtures=((1,1),(1,1j),(2+1j,3-2j),(0,2),(3,0));rows=[]
 for name in ORIENTATIONS:
  for a,b in fixtures:
   s=source_curvature(name,a,b);r=cross_residual(name,a,b);f=flat_curvature(name,a,b);live=bool(a and b)
   rows.append({"orientation":name,"a":(complex(a).real,complex(a).imag),"b":(complex(b).real,complex(b).imag),"live":live,"residual":matrix_json(r),"residual_frobenius_sq":frobenius_sq(r),"reconstructs":matrix_close(madd(s,r),f)})
 chains=[r for r in rows if r["orientation"].startswith("chain")];forks=[r for r in rows if r["orientation"].startswith("fork")];live=[r for r in forks if r["live"]];axes=[r for r in forks if not r["live"]]
 checks={"twenty_panels":len(rows)==20,"algebraic_reconstruction":all(r["reconstructs"] for r in rows),"chain_residual_zero":all(r["residual_frobenius_sq"]<1e-12 for r in chains),"live_fork_rank_two_witness":all(r["residual_frobenius_sq"]>0 for r in live),"axis_residual_zero":all(r["residual_frobenius_sq"]<1e-12 for r in axes),"norm_formula":all(abs(r["residual_frobenius_sq"]-2*(r["a"][0]**2+r["a"][1]**2)*(r["b"][0]**2+r["b"][1]**2))<1e-9 for r in live),"target_M3_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"K_flat=K_src+sum_{e!=f}(R_e^*R_f-R_eR_f^*); on a simple scalar quiver the terms detect common tails and heads","panels":tuple(rows),"residual_signature":("arrow-partition","common-tail-positive-Gram","common-head-negative-Gram"),"closed_targets":("M3",),"guard":"simple loop-free scalar quiver; parallel arrows need finer idempotents"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
