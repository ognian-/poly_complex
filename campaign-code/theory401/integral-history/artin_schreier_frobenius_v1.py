from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;counts=[]
for n in range(1,7):
 F=GF(3**n,name='a');zero=sum(1 for y in F if (y**4-y**2).trace()==0);N=1+3*zero;counts.append(N);print('count',n,N,flush=True)
P=PolynomialRing(QQ,'T');T=P.gen();power=[3**n+1-counts[n-1]for n in range(1,7)];coeff=[QQ(1)]
for k in range(1,7):coeff.append(-sum(coeff[k-i]*power[i-1]for i in range(1,k+1))/k)
weil=sum(coeff[i]*T**i for i in range(7));assert all(c in ZZ for c in coeff)
F=GF(27,name='a');pts=[(y,v)for y in F for v in F if v**3-v==y**4-y**2];fixed={}
for a in range(3):
 for b in range(3):
  number=1+sum(y**3==y+F(b) and v**3==v+F(b)*y+F((a+b*(b-1)//2)%3)for y,v in pts);fixed[a,b]=number
K=CyclotomicField(3);z=K.gen();eig=[]
# Fixed Frob(P)=g(P) computes Tr(Frob g^-1), hence + character in inverse Fourier formula.
for r in range(3):
 for s in range(3):
  lam=sum(K(4-fixed[a,b])*z**(r*a+s*b)for a in range(3)for b in range(3))/9
  if r==0:assert lam==0
  else:assert lam*lam.conjugate()==3;eig.append({'character':[r,s],'Frobenius_eigenvalue':str(lam),'norm':str(lam*lam.conjugate())})
PK=PolynomialRing(K,'T');assert prod(1-K(e['Frobenius_eigenvalue'])*PK.gen()for e in eig)==PK(weil)
out={'schema':'Theory401ActualASJointFrobeniusDeck-v1','curve':'v^3-v=y^4-y^2 over F3, unique point at infinity','point_counts':counts,'H1_Frobenius_power_traces':power,'zeta_numerator':str(weil),'factorization':str(weil.factor()),'joint_fixed_points':[{'a':a,'b':b,'fixed_Frob_equals_deck':n}for(a,b),n in fixed.items()],'cyclotomic_relation':'zeta3^2+zeta3+1=0','six_character_eigenvalues':eig,'method':'Count trace-zero Artin-Schreier fibres in six actual finite fields, then reconstruct by Newton identities. Independently count fixed points Frob(P)=A^a B^b(P) over F27 and Fourier transform their Lefschetz traces against six known multiplicity-one deck characters.','guards':['This is an actual arithmetic Frobenius characteristic polynomial and joint character decomposition, not a printed primitive integral Tate basis.','Cyclotomic projectors divide by9; integral lattices at3 cannot be reconstructed by these projectors. At ell not3, projectors live after adjoining zeta3.','Prime-to3 geometric cycles, comparison to the original complex open and its mixed Hodge structure remain separate.'],'automatic_promotions':0}
(D/'artin-schreier-frobenius-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('DONE',weil,flush=True)
