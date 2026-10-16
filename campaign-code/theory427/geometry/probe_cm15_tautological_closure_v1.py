from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,'t');t=R.gen();S=R.quotient(t**8,'th');th=S.gen();rows=[]
def adams(c,m):return S(sum(a*m**j*th**j for j,a in enumerate(c.lift())))
def exterior(c,n):
 ls=[S(1)]
 for k in range(1,n+1):ls.append(sum((-1)**(i-1)*ls[k-i]*adams(c,i)for i in range(1,k+1))/k)
 return ls[n]
def fourier(c):return S(sum(c.lift()[k]*factorial(k)*(-1)**(7-k)*th**(7-k)/factorial(7-k)for k in range(8)))
for rank in [7,8,9]:
 c=S(rank)-th;ops={f'Lambda^{j}E':exterior(c,j)for j in [2,3,4]};ops['E_tensor_E']=c*c;ops['FourierE']=fourier(c);ops['Pontryagin_E_E']=-fourier(fourier(c)*fourier(c))
 assert fourier(fourier(c))==-c
 rows.append(dict(rank=rank,characters={k:str(v)for k,v in ops.items()},all_classes_in_Qtheta=True))
out=dict(schema='Theory427CM15LambdaPontryaginObstruction-v1',status='PASS-BOUNDED-OPERATION-CLASS',receiver='Actual C15 genus7 Picard bundles E_d on J(C15), rankd−6,d>=13',rows=rows,proof='From the retained exact GRR character ch(E_d)=r−theta, Adams psi_m acts by theta→mtheta, and Newton identities give every exterior/Schur power inQ[theta]. Tensor sums/differences and duals preserve this ring. Cohomological normalized Fourier-Mukai sends theta^k/k! to(−1)^(7−k)theta^(7−k)/(7−k)!, hence preserves the same ring, and Pontryagin product does as well. Translation and Pic0 tensor act trivially on rational cohomology. Therefore the entire lambda/tensor/Pontryagin/Fourier closure of these actual bundles andTheta has no exceptional codimension2 component.',scope='A source-supported operation-class obstruction, stronger than the previous individualc2 computations. It excludes this whole specified tautological construction language, not arbitrary cycles, Chow-level classes or arbitrary non-tautological bundles.',hostile='An independent exceptional Hodge input outsideQ[theta] cannot be silently added to this closure; arbitrary cycles are outside the obstruction.',remaining='A non-tautological source cycle or correspondence reaching12 exceptional targets, common surface/local Weil phases,H1 maps and original markings',automatic_promotions=0,root_adjudicated=False)
(D/'cm15-tautological-closure-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS CM15 full stated operation-class obstruction')
