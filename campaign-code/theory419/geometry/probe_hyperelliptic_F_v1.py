from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,'x');x=R.gen();out=[]
def reduce_form(N,k,f):
 # N dx/y^(2k+1), use exact d(S/y^(2k-1)); all rational identities checked.
 while k>0:
  S=((-2*inverse_mod(f.derivative(),f)*N)/(2*k-1))%f
  deriv=S.derivative()*f-QQ(2*k-1)/2*S*f.derivative()
  assert (N-deriv)%f==0
  N=(N-deriv)//f;k-=1
 while N.degree()>=f.degree()-1:
  n=N.degree();j=n-f.degree()+1;c=N[n]/(QQ(f.degree())/2+j)
  N-=c*(j*x**(j-1)*f+x**j*f.derivative()/2) if j else c*f.derivative()/2
 return N
for g in [2,3]:
 d=2*g+1;f=x**d-1;C=matrix(QQ,2*g)
 for i in range(g):C[i,i]=1
 for j in range(1,g+1):C[d-j-1,g+j-1]=QQ(d-2*j)/2
 rows=[]
 for N in [4,8,12,18]:
  F=matrix(QQ,2*g)
  for i in range(2*g):
   h=R(0)
   for k in range(N):h+=reduce_form(3**(k+1)*binomial(QQ(-1)/2,k)*x**(3*i+2+d*k),1+2*k,f)
   F[:,i]=vector(QQ,[h[j]for j in range(2*g)]).column()
  Fc=C.inverse()*F*C
  assert all(a.valuation(3)>=0 for a in Fc.list())
  Z=Zmod(9);M=Fc.change_ring(Z)
  rows.append(dict(binomial_terms=N,F_mod9=[list(map(int,r))for r in M],mod81=[list(map(int,r))for r in Fc.change_ring(Zmod(81))],exact_F_rational=[list(map(str,r))for r in Fc]))
 print('g',g,'stable mod9',all(r['F_mod9']==rows[-1]['F_mod9']for r in rows[1:]),flush=True)
 old=json.load(open('campaign-code/theory417/geometry/hyperelliptic-BT1-output-v1.json'))['receivers'][g-2]
 M=matrix(Zmod(9),rows[-1]['F_mod9']);assert M.change_ring(GF(3))==matrix(GF(3),old['F'])
 # Integral Cech cup is -2J; scalar cancels in adjoint.
 J=block_matrix([[zero_matrix(ZZ,g),identity_matrix(ZZ,g)],[-identity_matrix(ZZ,g),zero_matrix(ZZ,g)]]).change_ring(Zmod(9));V=J.inverse()*M.transpose()*J
 assert M.transpose()*J*M==3*J and M*V==V*M==3
 out.append(dict(genus=g,curve=str(f),Cech_to_affine=[list(map(str,r))for r in C],rows=rows,F_mod9=rows[-1]['F_mod9'],V_mod9=[list(map(int,r))for r in V],matches_original_BT1=True,pairing_adjunction=True,remaining='Finite truncation is a candidate until an explicit reduction precision/tail theorem is matched to this actual Cech lattice. No Z3 unit gauge or full crystalline operator admitted.'))
(D/'hyperelliptic-F-output-v1.json').write_text(json.dumps(dict(schema='Theory419HyperellipticFrobeniusCandidate-v1',status='PASS-FINITE-TRUNCATIONS',automatic_promotions=0,rows=out,seconds=time.time()-start),indent=2,default=int)+'\n')
