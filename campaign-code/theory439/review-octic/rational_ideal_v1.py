"""Reconstruct the rational descended ideal through field-generator elimination."""
from pathlib import Path
import json,time
from sage.all import QQ,PolynomialRing
P=Path(__file__).resolve().parent;ROOT=P.parents[2];start=time.time()
source=json.loads((ROOT/'campaign-code/theory439/octic/nonzero-rational-orbit-scheme-output-v1.json').read_text())
S=PolynomialRing(QQ,names=('loc','p','j','x0','x1','x2','x3','x4','x5'),order='lex')
loc,p,j,x0,x1,x2,x3,x4,x5=S.gens();A=x0*x1;B=x3*x4;U=x0**4+x1**4;W=x3**4-x4**4
# p=c, j=i; these relations reconstruct the eight components before contraction.
equations=[p**4+2,j*j+1,x2*x2-p*A,p*x5*x5-(j-1)*B,U-j*W,loc*A*B-1]
gb=S.ideal(equations).groebner_basis()
R=PolynomialRing(QQ,names=('x0','x1','x2','x3','x4','x5'),order='degrevlex');x=R.gens()
convert=S.hom([0,0,0,*x],R)
J=R.ideal([convert(f) for f in gb if all(f.degree(v)==0 for v in (loc,p,j))])
def decode(ts):return R({tuple(t['powers']):QQ(t['coefficient']) for t in ts})
reported=R.ideal([decode(ts) for ts in source['saturated_generators']])
assert J==reported
hp=J.hilbert_polynomial();assert str(hp)==source['hilbert_polynomial']
x0,x1,x2,x3,x4,x5=x;A=x0*x1;B=x3*x4;U=x0**4+x1**4;W=x3**4-x4**4;T=x2*x2*x5*x5+A*B
raw=R.ideal([x2**8+2*A**4,T*T+(A*B)**2,A*B*U-T*W])
assert raw!=J and all(J.reduce(f)==0 for f in raw.gens())
F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
assert J.reduce(F)==0
raw_boundary_witness=next(f for f in J.gens() if raw.reduce(f)!=0)
out={'status':'PASS','automatic_promotions':0,'alternate_method':'Eliminate p,i and localization from the explicit field extension; no author formula imported into the reconstruction.',
     'same_rational_ideal':True,'saturated_generator_count':len(J.groebner_basis()),'hilbert_polynomial':str(hp),'degree':int(2*hp.leading_coefficient()),
     'ambient_equation_reduces_to_zero':True,'saturation_required':True,'boundary_witness':str(raw_boundary_witness),
     'elapsed_seconds':time.time()-start}
(P/'rational-ideal-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
