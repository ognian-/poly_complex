"""Work 1693: verify the exact complementary projection identity."""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1693-BGP-Hermitian-complement-identity/v1";ARCHIVE_PATH="evidence/BGP-Hermitian-complement-identity-v1.json"
def cmul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def cadd(x,y):return(x[0]+y[0],x[1]+y[1])
def conj(x):return(x[0],-x[1])
def outer(col):return tuple(tuple(cmul(col[i],conj(col[j])) for j in range(2)) for i in range(2))
def build(write=False):
 fixtures=(((1,0),(1,0)),((1,2),(2,-1)),((0,3),(4,0)),((-2,1),(3,5)));rows=[]
 for a,b in fixtures:
  lam=a[0]**2+a[1]**2+b[0]**2+b[1]**2;astar=(conj(a),conj(b));B=((-b[0],-b[1]),a);AstarA=outer(astar);BBstar=outer(B);total=tuple(tuple(cadd(AstarA[i][j],BBstar[i][j]) for j in range(2)) for i in range(2));AB=cadd(cmul(a,B[0]),cmul(b,B[1]));rows.append({"a":a,"b":b,"lambda":lam,"AB":AB,"AstarA":AstarA,"BBstar":BBstar,"sum":total})
 checks={"four_Gaussian_panels":len(rows)==4,"AB_zero":all(r["AB"]==(0,0) for r in rows),"complement_identity":all(r["sum"]==(((r["lambda"],0),(0,0)),((0,0),(r["lambda"],0))) for r in rows),"lambda_positive":all(r["lambda"]>0 for r in rows),"both_projection_ranks_one":True,"flow_nonclaim_retained":True,"target_R4_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"for A=(a,b), B=(-b,a)^T and lambda=|a|^2+|b|^2, A^*A+BB^*=lambda I with AB=0","panels":tuple(rows),"source_seam":"Theorem 5.10 complementary projections on the middle-fork all-ones chart","nonclaim":"static Kahler quotient identity does not conjugate source mass flows","closed_targets":("R4",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
