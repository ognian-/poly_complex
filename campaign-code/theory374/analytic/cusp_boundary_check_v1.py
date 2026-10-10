from sage.all import QQ,RealIntervalField
from pathlib import Path
import json
R=RealIntervalField(192);O=Path(__file__).resolve().parent;u=4;ts=[R(2)**(R(-20)+R(3)*j/64) for j in range(513)];ws=[(( -ts[j]).exp()-(-ts[j+1]).exp())/2 for j in range(512)];cs=[3/(4*ts[j]*ts[j+1]) for j in range(512)];L=R.pi()*R(3).sqrt();rows=[]
def iv(x):return {'lower_exact':str(x.lower().exact_rational()),'upper_exact':str(x.upper().exact_rational()),'display':str(x)}
for j in range(8):
 x=QQ(1)/2**(23+j);xx=R(x);psi=sum(w*(1+c*xx*xx).log() for w,c in zip(ws,cs));GN=(-4*psi).exp();atom=8*xx*sum(w*c/(1+c*xx*xx) for w,c in zip(ws,cs))*GN;origlower=2*R(3).sqrt()*(-(L+4*R(3).sqrt())*xx).exp()*R(8).arctan();diff=origlower-atom;assert diff.lower()>QQ(33)/8;rows.append(dict(x=str(x),finite512_derivative_magnitude=iv(atom),original_derivative_lower=iv(origlower),difference_certified_lower=iv(diff)))
(O/'cusp-boundary-exact-grid-v1.json').write_text(json.dumps(dict(schema='Theory374Actual512CuspBoundaryGrid-v1',status='PASS',rows=rows,original_derivative_evaluation='rigorous truncated-y lower bound, not a claimed exact quadrature',whole_finite_atom_derivative='all512 actual positive weights/scales with outward elementary arithmetic',automatic_promotions=0),indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',points=len(rows),first=rows[0])))
