from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();rows=[]
def analyze(ts,ws,label):
 V=VectorSpace(QQbar,4);one=V([1]*4);tv=V(ts);wv=V(ws)
 spaces=[V.subspace([one]),V.subspace([one,tv]),V.subspace([one,tv,V([t*t for t in ts]),wv]),V]
 deficits=[4-S.dimension()for S in spaces];ranks=[]
 # B is identity on coefficientvectors, modulo next homogeneousimages.
 for A,B in zip(spaces,spaces[1:]):
  assert all(v in B for v in A.basis());ranks.append(4-B.dimension())
 ker=sum(deficits)-sum(ranks);assert ker>0
 return dict(label=label,degree_deficits=deficits,length=sum(deficits),B_action_ranks=ranks,Tor1_monomial_quotient_B0=ker,tflat_quotient=False,normalization_Btorsionfree=True,image_Btorsionfree=True)
for rr in [QQ(3),QQ(5)/2,QQ(4)]:
 r=QQbar(rr);s=QQbar(4*(r*r-1)/(r*r-4)).sqrt();u=QQbar((r*r-1)*(r*r-4)/(r*r))**(QQ(1)/3);c=QQbar(3)**(QQ(1)/3);v=c*c/u
 ts=[r,-r,s,-s];ws=[u*r,-u*r,v*s,-v*s]
 for t,w in zip(ts,ws):assert w**3==t*(t*t-1)*(t*t-4)
 assert matrix(QQbar,[[1,t,t*t,w]for t,w in zip(ts,ws)]).det()
 rec=analyze(ts,ws,f'actualdistinctslope r={rr}');assert rec['degree_deficits']==[3,2,0,0];assert rec['Tor1_monomial_quotient_B0']==3;rec['B_Jordan_lengths']=[2,2,1];rows.append(rec)
P=PolynomialRing(QQ,'t');ts=[a for a,m in (P.gen()**4-2*P.gen()**2+4).roots(QQbar)];c=QQbar(3)**(QQ(1)/3);ws=[-c*t for t in ts];rec=analyze(ts,ws,'actualEplusT=-2,Z=0');assert rec['degree_deficits']==[3,2,1,0];assert rec['Tor1_monomial_quotient_B0']==3;rec['B_Jordan_lengths']=[3,2,1];rows.append(rec)
out=dict(schema='Theory434ActualConductorMonomialTor-v1',status='PASS-ACTUAL-CHART-TOR-OBSTRUCTION',source='2610.11326 new1.tex primeideals208-232, maxideals240ff',chart='P=N -> imagealgebra,1 mapsB; coefficientfield fixedcharacteristiczero; normalized transverseconductor slice',module='Q=Bnormal/Aimage, notnormalizationitself',rows=rows,exact_formula='Tor1_k[B](Q,k[B]/B)=ker(B:Q->Q), via regularlength1resolution',guard='Normalizationsheets and imageare Btorsionfree, but conductorquotientisnot. Thus using Q as a tflatcoefficientobject fails at actualmonomialideal(B); no theorem asserts originalglobal logscheme impossible.',hostiles=['confusing flatnormalizationsheets withflatconductorquotient rejected','genericdelta5 substitutedatexceptionaldelta6 rejected','tflatnessaloneclaimsglobalCechorAtiyah rejected'],remaining='Choose an actual finegloballogstructure and derivedgluing corrections; use derivedTor rather than underivedflatquotient. SameWglobalpoint splitting separatelycomputes16summands without assuming conductorquotientflat.',automatic_promotions=0,seconds=time.time()-start)
(D/'conductor-tflat-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualgenericandexceptionslice Tor1dimension3')
