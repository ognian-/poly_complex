from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;G=R/'campaign-code/theory426/geometry';start=time.time()
def read(p):return json.loads(Path(p).read_text())
crystal=[]
for row in read(G/'crystalline-selection-output-v1.json')['rows']:
 n=row['extension_degree'];P=PolynomialRing(ZZ,'x');mod=P(row['field_modulus']);K=Qq(ZZ(3)**n,prec=140,names='a',modulus=mod);a=K.gen()
 for sel in row['selected']:
  Y=matrix(K,[[sum((K(ZZ(c))*a**i for i,c in enumerate(x['coefficients'])),K(0)).add_bigoh(x['absolute_precision'])for x in rr]for rr in sel['matrix']])
  minors=[Y.matrix_from_columns(list(js)).det()for js in combinations(range(6),Y.nrows())]
  finite=[x for x in minors if x and x.valuation()<x.precision_absolute()]
  assert finite and min(x.valuation()for x in finite)==sel['cokernel_length']
  # Independent exterior-volume calculation, not the author's pivot routine.
  crystal.append(dict(target=row['target'],coefficient_shift=sel['c_perturbation'],maximal_minors=len(minors),least_determinant_valuation=int(min(x.valuation()for x in finite)),claimed_length=sel['cokernel_length']))
 print('crystal',row['target'],flush=True)
conductor=[]
P=PolynomialRing(QQ,names=('r','v','u','s'));r,v,u,s=P.gens()
for m in (2,3,5):
 T=matrix(P,m);T[0,m-1]=v
 for j in range(m-1):T[j+1,j]=1
 U=u*identity_matrix(P,m)-r*T;V=s*identity_matrix(P,m)-v*T
 assert U*V==V*U
 J=matrix(P,m,m,lambda i,j:int(i+j==m-1));assert J*T==T.transpose()*J and J.det() in (1,-1)
 # Direct cokernel equations include t^m=v, u=rt, s=vt.
 A=PolynomialRing(QQ,names=('r','t','u','s'));rr,tt,uu,ss=A.gens();I=A.ideal(uu-rr*tt,ss-tt**(m+1))
 assert I.dimension()==2
 conductor.append(dict(m=m,commuting_Koszul=True,perfect_duality=True,quotient_dimension=2))
supports=read(G/'support-reconstruction-output-v1.json')
P=PolynomialRing(QQ,'b');K=NumberField(P.gen()**6+QQ(9)/16,'b');b=K.gen();P=PolynomialRing(K,names=('t','z','u'));t,z,u=P.gens();Q=t*z-b*b*u*u;B=b*u*(t*t+z*z/3);F=t**5*z-QQ(10)/9*t**3*z**3+QQ(1)/9*t*z**5-u**6
assert P.ideal(Q).reduce(F-B**2)==0
assert P.ideal(Q).reduce(F-(B+u**3)**2)!=0
out=dict(status='PASS',crystalline_exterior_minor_checks=crystal,conductor_changed_checks=conductor,split_conic_identity=True,split_conic_wrong_cubic_rejected=True,seconds=time.time()-start,automatic_promotions=0)
(D/'independent-geometry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
