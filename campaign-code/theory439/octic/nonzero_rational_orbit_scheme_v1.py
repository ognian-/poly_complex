"""An explicit rational saturated ideal for the seed's eight-scheme orbit."""
import json,time
from pathlib import Path
from sage.all import QQ,PolynomialRing
P=Path(__file__).resolve().parent;started=time.time()
S=PolynomialRing(QQ,names=('loc','x0','x1','x2','x3','x4','x5'),order='lex')
loc,x0,x1,x2,x3,x4,x5=S.gens();A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4
W=x3**4-x4**4;T=x2**2*x5**2+A*B
gens=[x2**8+2*A**4,T**2+(A*B)**2,A*B*U-T*W]
J=S.ideal(gens+[loc*A*B-1]);gb=J.groebner_basis()
eliminated=[f for f in gb if f.degree(loc)==0]
R=PolynomialRing(QQ,names=('x0','x1','x2','x3','x4','x5'),order='degrevlex');xx=R.gens()
conv=S.hom([0,*xx],R);G=R.ideal([conv(f)for f in eliminated]);gb2=G.groebner_basis()
F=xx[0]**8+xx[1]**8-xx[2]**8+xx[3]**8+xx[4]**8-xx[5]**8
assert G.reduce(F)==0
hp=G.hilbert_polynomial()
assert hp.degree()==2 and hp.leading_coefficient()*2==128
def encode(f):return [{'powers':[int(t)for t in ex],'coefficient':str(co)}for ex,co in f.dict().items()]
out=dict(schema='Theory439NonzeroQOrbitScheme-v1',status='PASS',automatic_promotions=0,native_ports=0,
         defining_formula='(x2^8+2A^4, T^2+(AB)^2, AB*U-T*W):(AB)^infinity; A=x0x1,B=x3x4,U=x0^4+x1^4,W=x3^4-x4^4,T=x2^2*x5^2+AB',
         coefficient_field='Q',saturation_method='lex elimination of loc with loc*x0*x1*x3*x4-1',
         saturated_generators=[encode(f)for f in gb2],saturated_generator_count=len(gb2),
         hilbert_polynomial=str(hp),degree=128,signed_Fermat_equation_remainder_zero=True,
         splitting_over_L='Eight distinct reduced conjugates of normalized scheme key(0,1,0): p^4=-2, i=p*q+1, i^2=-1, U=i*W on the open AB nonzero. p=c,q=c*zeta8.',
         support_cycle='Multiplicity one for each component; geometric irreducibility and reducedness justified in the proof.',
         residual_class='[W_Q]-16h^2, whose L base change is the sum of the eight primitive residual classes.',fixed_basis_coordinates=[2,0,0,0,-5,0],
         elapsed_seconds=time.time()-started)
(P/'nonzero-rational-orbit-scheme-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:out[k]for k in['status','saturated_generator_count','hilbert_polynomial','degree','elapsed_seconds']}),flush=True)
