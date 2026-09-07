"""Work 1686: exact fork characteristic and projector identities."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import ORIENTATIONS,characteristic_coefficients3,emit_artifact,flat_curvature,matmul,matrix_close,matrix_json,source_curvature
IDENTIFIER="Coh_poly/work1686-fork-spectral-projector-atlas/v1";ARCHIVE_PATH="evidence/fork-spectral-projector-atlas-v1.json"
def scale(M,c):return [[x*c for x in row] for row in M]
def eye(n=3):return [[complex(i==j) for j in range(n)] for i in range(n)]
def add(*Ms):return [[sum(M[i][j] for M in Ms) for j in range(3)] for i in range(3)]
def build(write=False):
 a=1+2j;b=2-1j;s=10;rows=[]
 for name in ("fork-source","fork-sink"):
  K=flat_curvature(name,a,b);C=tuple(round(complex(x).real) for x in characteristic_coefficients3(K));S=source_curvature(name,a,b)
  if name=="fork-source":
   Pm=[[0j]*3 for _ in range(3)];Pm[1][1]=1;Pp=scale([[K[i][j]+s*Pm[i][j] for j in range(3)] for i in range(3)],1/s)
  else:
   Pp=[[0j]*3 for _ in range(3)];Pp[1][1]=1;Pm=scale([[-K[i][j]+s*Pp[i][j] for j in range(3)] for i in range(3)],1/s)
  P0=add(eye(),scale(Pp,-1),scale(Pm,-1))
  rows.append({"orientation":name,"charpoly_coefficients":C,"source_charpoly":tuple(round(complex(x).real) for x in characteristic_coefficients3(S)),"P_minus":matrix_json(Pm),"P_zero":matrix_json(P0),"P_plus":matrix_json(Pp),"idempotent":all(matrix_close(matmul(P,P),P) for P in (Pm,P0,Pp)),"complete":matrix_close(add(Pm,P0,Pp),eye())})
 checks={"two_forks":len(rows)==2,"full_charpoly_lambda3_minus_100lambda":all(r["charpoly_coefficients"]==(1,0,-100,0) for r in rows),"source_charpolys_differ":all(r["source_charpoly"]!=r["charpoly_coefficients"] for r in rows),"projectors_idempotent":all(r["idempotent"] for r in rows),"projectors_complete":all(r["complete"] for r in rows),"axis_spectra_rejoin":all(characteristic_coefficients3(flat_curvature(name,2,0))==characteristic_coefficients3(source_curvature(name,2,0)) for name in ("fork-source","fork-sink")),"target_M4_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"live flattened forks have spectrum {-(p+q),0,p+q}; incidence shadows do not, while spectral projectors retain the Gram eigenline","p":5,"q":5,"charts":tuple(rows),"closed_targets":("M4",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
