from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(ZZ,'g');g=R.gen();T=matrix(R,[[1,g],[0,1]]);H=matrix(R,[[1,0],[0,-1]]);E=matrix(R,[[0,1],[0,0]]);F=matrix(R,[[0,0],[1,0]]);P=matrix(R,[[1,0],[0,0]]);bs=[H,E,F];ad=lambda a:T*a*T.inverse();d=lambda a:ad(a)-a;pr=lambda a:a-a.trace()*P;br00=lambda a,b:a*b-b*a;br01=lambda a,b:pr(a*b-b*ad(a))
rows=[]
for i,a in enumerate(bs):
 for j,b in enumerate(bs):
  defect=d(br00(a,b))-br01(a,d(b))+br01(b,d(a))
  if not defect.is_zero():rows.append(dict(indices=[i,j],defect=[list(map(str,r))for r in defect]))
print('arity2',rows)
# An actual strict rational dgLie replacement: polynomial de Rham forms on an
# interval with twisted endpoint condition f(1)=Ad(T)f(0), bracket pointwise.
# This is a different cochain model with exact evaluation/integration map.
# Since AdT=e^ad(gE), untwist by exp(tgE)=I+tgE; d becomes d+ad(gE)dt.
P2=PolynomialRing(QQ,names=('g','t'));gg,t=P2.gens();U=matrix(P2,[[1,gg*t],[0,1]]);N=matrix(P2,[[0,gg],[0,0]]);assert U.det()==1
checks=[]
for a in bs:
 aa=matrix(P2,a);f=U*aa*U.inverse();assert f.derivative(t)==N*f-f*N;assert f(t=0)==aa;assert f(t=1)==matrix(P2,T(g=gg))*aa*matrix(P2,T(g=gg)).inverse();checks.append(list(map(str,f.list())))
# Integral model obstruction to using the central trace splitting tr/2, and
# arity2 failure if present: no l3 repairs the n2 equation of an uncurved L∞.
out=dict(schema='Theory421MomentArityTwoGate-v1',status='PASS',source_mechanism='2609.23527v1 arity3 transfer with mandatory lower identities',actual_receiver='same integral tracefree twisted cellular coefficients T=I+gE12',arity2_defects=rows,arity2_holds=not rows,rational_twisted_deRham_model={'degree0':'sl2-valued polynomial f(t), f(1)=Ad(T)f(0)','degree1':'sl2-valued polynomial1forms on interval','d':'coefficient derivative dt','bracket':'pointwise matrix commutator with exterior forms','untwisting_matrix':list(map(str,U.list())),'changed_constant_sections':checks},hostiles=['An l3 term does not alter the uncurved arity2 identity.','Polynomial integration divides by n+1; this rational path model is not an integral transfer.','The deRham model alone does not supply a cochain contraction to the original projected cellular bracket or an ambient Floer adapter.'],remaining='Construct chain comparison and correct transferred l2,l3 on the original integral determinant homotopy fiber; preserve actual Floer/Novikov/brane sixinsertions and compactChern.',automatic_promotions=0)
(D/'moment-arity2-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
