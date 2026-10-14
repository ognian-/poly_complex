from sage.all import *
from pathlib import Path
import json,itertools
P=Path(__file__).parent;K=CyclotomicField(8);z=K.gen();ii=z*z;cs=[z**(-3)*(3+4*ii)/5,z**(-3),z**(-3)];R=PolynomialRing(K,'x',6);xs=R.gens();poly=R(1)
for j,c in enumerate(cs):poly*=xs[2*j]**2+c*xs[2*j]*xs[2*j+1]+c*c*xs[2*j+1]**2
Jac=R.ideal([x**3 for x in xs]);lins=[xs[2*j]-cs[j]*xs[2*j+1]for j in range(3)];assert all(Jac.reduce(f*poly)==0 for f in lins)
mons=sorted({ex for x in xs for ex in Jac.reduce(x*poly).exponents()});A=matrix(K,[[Jac.reduce(x*poly).monomial_coefficient(R.monomial(*ex))for ex in mons]for x in xs]);assert A.rank()==3
restriction=sum((cs[j]**4+1)*xs[2*j+1]**4 for j in range(3));assert restriction!=0
# Source Proposition5.1 period formula withbeta'_0=0 givesall243 affinePham periods.
raw=[]
for tail in itertools.product(range(3),repeat=5):
 b=(0,)+tail;v=K(1)
 for j,c in enumerate(cs):
  diff=b[2*j+1]-b[2*j];v*=sum((c*z**(2*diff-1))**l-(c*z**(2*diff+1))**l for l in range(1,4))
 raw.append(v/(4**3*2*prod(cs)))
normal=next(v for v in raw if v);ratios=[QQ(v/normal)for v in raw];scale=lcm(q.denominator()for q in ratios);clambda=scale/normal
assert all((clambda*v)in QQ for v in raw)
out={'schema':'Theory403DFVFakeLinearExecution-v1','source':'2112.14818v2 Theorem1.1 andProposition5.1','receiver':'Fermatquarticfourfold inP5, n=4,d=4; satisfiesd>=2+6/n','c_even':list(map(str,cs)),'c_lambda':str(clambda),'P_lambda':str(clambda*poly),'full_affine_Pham_periods_normalized':[str(clambda*v)for v in raw],'rational_period_count':len(raw),'linear_annihilator':list(map(str,lins)),'linear_annihilator_dimension':3,'putative_plane_containment_remainder':str(restriction),'containment_rejected':True,'degree8_transfer':False,'integral_projective_saturation_claim':False,'automatic_promotions':0}
(P/'fake-linear-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS genuine rationalfakeclass243periods, reconstructedplane failscontainment',flush=True)
