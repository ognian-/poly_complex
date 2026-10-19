"""An explicit rational saturated ideal for the seed's eight-scheme orbit."""
import json,time
from pathlib import Path
from sage.all import QQ,PolynomialRing
P=Path(__file__).resolve().parent;started=time.time()
S=PolynomialRing(QQ,names=('loc','x0','x1','x2','x3','x4','x5'),order='lex')
loc,x0,x1,x2,x3,x4,x5=S.gens();A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4
gens=[B*x2**2-A*x5**2,x2**8+2*A**4,U**2+V**2]
J=S.ideal(gens+[loc*A*B-1]);gb=J.groebner_basis()
eliminated=[f for f in gb if f.degree(loc)==0]
R=PolynomialRing(QQ,names=('x0','x1','x2','x3','x4','x5'),order='degrevlex');xx=R.gens()
conv=S.hom([0,*xx],R);G=R.ideal([conv(f)for f in eliminated]);gb2=G.groebner_basis()
F=xx[0]**8+xx[1]**8-xx[2]**8+xx[3]**8+xx[4]**8-xx[5]**8
assert G.reduce(F)==0
hp=G.hilbert_polynomial()
assert hp.degree()==2 and hp.leading_coefficient()*2==128
def encode(f):return [{'powers':[int(t)for t in ex],'coefficient':str(co)}for ex,co in f.dict().items()]
out=dict(schema='Theory439QOrbitScheme-v1',status='PASS',automatic_promotions=0,native_ports=0,
         defining_formula='(x2^2*x3*x4-x5^2*x0*x1, x2^8+2*(x0*x1)^4, (x0^4+x1^4)^2+(x3^4+x4^4)^2):(x0*x1*x3*x4)^infinity',
         coefficient_field='Q',saturation_method='lex elimination of loc with loc*x0*x1*x3*x4-1',
         saturated_generators=[encode(f)for f in gb2],saturated_generator_count=len(gb2),
         hilbert_polynomial=str(hp),degree=128,signed_Fermat_equation_remainder_zero=True,
         splitting_over_L='Eight distinct reduced (2,2,4) surfaces with common quadric coefficient lambda^4=-2 and quartic factor U=mu V, mu^2=-1.',
         support_cycle='Multiplicity one for each component; geometric irreducibility and reducedness justified in the proof.',
         residual_class='[W_Q]-16h^2, whose L base change is the sum of the eight primitive residual classes.',
         elapsed_seconds=time.time()-started)
(P/'rational-orbit-scheme-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:out[k]for k in['status','saturated_generator_count','hilbert_polynomial','degree','elapsed_seconds']}),flush=True)
