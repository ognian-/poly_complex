"""Positive-degree singular kernel and nonzero Witt FdV chains, not a full quotient presentation."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
P=PolynomialRing(GF(3),names=('t','e'));t,e=P.gens();B=PolynomialRing(GF(3),names=('t','d'));u,d=B.gens()
def trunc(f,n,var,base):return base(sum(c*prod(base.gens()[j]**z[j]for j in range(2))for z,c in base(f).dict().items()if z[1]<n))
def A(f):return trunc(f,10,e,P)
def deriv(f):return(A(P(f).derivative(t)),trunc(P(f).derivative(e),9,e,P))
def im(f):return trunc(B(P(f)(u,d**3)),27,d,B)
def imform(z):return(im(z[0]),B(0))
# Omega_A=A dt directsum A/(e9) de; target e->d3 kills de.
rows=[]
for i in range(7):
 for j in range(10):
  a=t**i*e**j;df=deriv(a);target=(im(a).derivative(u),im(a).derivative(d));assert imform(df)==target
  for direction in [0,1]:
   if direction==1 and j==9:continue
   f=(a,P(0))if direction==0 else(P(0),a)
   killed=imform(f)==(0,0);expected=direction==1 or j==9;assert killed==expected
   rows.append(dict(t_degree=i,e_degree=j,direction=['dt','de'][direction],killed=killed))
assert deriv(t*e**9)==(e**9,0) and imform(deriv(t*e**9))==(0,0)
assert deriv(e)==(0,1)and im(e)!=0 and imform(deriv(e))==(0,0)
# FdV=d, valid at odd p; iterate on dV^k(te9).
chains=[dict(length=k+1,element='dV^%s([t e^9])'%k,F_iterates=['dV^%s([t e^9])'%(k-j)if j<k else'e^9 dt != 0'for j in range(1,k+1)],nonzero=True,coefficient_F_kills=True)for k in [1,2,3]]
out=dict(schema='Theory420PositiveWittDifferential-v1',status='PASS',receiver='A=F3[t,e]/e10 -> B=F3[t,d]/d27, e->d3; t untruncated',ordinary_form_kernel='(e9)A dt directsum A/(e9) de',changed_monomial_checks=len(rows),checks=rows,Witt_nonzero_chains=chains,proof='For x=t e9 in I, dx=e9 dt is nonzero in Omega_A. F^k dV^k(x)=dx by the odd-p Witt identity FdV=d. Hence dV^k(x) is a nonzero positive-degree kernel element at every length k+1, although Frobenius kills the corresponding degree-zero kernel. Naturality maps it to zero in B.',new_obstruction='The whole degree-one kernel contains de even though e does not lie in the degree-zero kernel. Therefore coefficient-kernel I plus dI is not a presentation of the differential kernel: de survives modulo I Omega_A+dI.',remaining='Complete positive-degree Witt kernel presentation with F,V,R,d and product relations; PD/Nygaard/solid and smooth AS3 markings remain.',authority='Exact ordinary-differential module arithmetic and source-axiom proof of nonzero higher-Witt classes; no full Witt complex computation',automatic_promotions=0,native_composable=False)
(D/'witt-positive-differential-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'positive kernel controls and all-length FdV witness')
