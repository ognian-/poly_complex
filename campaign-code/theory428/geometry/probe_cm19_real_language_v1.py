from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,'x');x=R.gen();K=CyclotomicField(19);z=K.gen();m=(z+z**-1).minpoly();assert m.degree()==9 and len(m.roots(AA,multiplicities=False))==9
F=NumberField(m,'t');t=F.gen();rows=[]
for j in[1,2,4,8]:
 u=t**j+t+1;assert all(sig(u*u)>0 for sig in F.embeddings(AA));rows.append(dict(degree=j,nonzero_square_positive_at_all_embeddings=True))
out=dict(schema='Theory428CM19RealEndomorphismLanguage-v1',status='PASS',receiver='Actual427genus9 involutionquotient ofdegree19cycliccurve; deckplusinverse descends andgivesrealcyclotomicoperatorT.',minimal_polynomial=str(m),real_embeddings=9,rows=rows,theorem='Noelement ofQ[T] squares to a strictlynegative rationalnumber; this entire additive/composition/inverseoperatorlanguage cannot supplyan imaginaryquadraticCMgenerator.',proof='T hasminimalpolynomial ofzeta19+zeta19^-1, givingthetotallyrealfieldQ(zeta19)^+. Underanyrealembeddingasquareisnonnegative. Thepolarizeddeckadjoint also makesT selfadjoint, buttherealembeddingargument alreadyexcludesJ²=−d for d>0.',scope='No claimthat thegenus9Jacobian lacksCM; otherendomorphisms canextenditsRMfield. NooriginalH1orCH2comparison followsfromRM.',remaining='An actualnonrealendomorphism/correspondence outsideQ[T], CMtype andmarkedH1/CH2map totherequestedtarget.',automatic_promotions=0,root_adjudicated=False)
(D/'cm19-real-language-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualrealdegree9operatorlanguageobstruction')
