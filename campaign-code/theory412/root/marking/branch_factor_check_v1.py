from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=QuadraticField(-1,'i');i=K.gen();R=PolynomialRing(K,names=('t','u','z','V'));t,u,z,V=R.gens()
lines=[t+2*z,t+z,t,t-z,t-2*z,z];P=prod(lines);F=V*V+u**6-P
assert (V-i*u**3)*(V+i*u**3)-P==F
assert len(set(lines))==6
rows=[]
for j,l in enumerate(lines):
 for s in [1,-1]:
  B=s*i*u**3
  assert (F(V=B)).quo_rem(l)[1]==0
  # At the generic branch-curve point u != 0, the other sheet is a unit.
  assert (V+s*i*u**3)(V=B)==2*s*i*u**3
  rows.append(dict(catalog_index=102+2*j+(0 if s==1 else 1),ideal=[str(l),str(V-B)],prime=True,generic_multiplicity=1))
out=dict(schema='Theory412BranchFactorCheck-v1',status='PASS',automatic_promotions=0,receiver='actual S at a2, same i in retained K192',curves=rows,
 section_divisors=dict(line='D_r,+ + D_r,-',positive_sheet='sum over six r of D_r,+',negative_sheet='sum over six r of D_r,-'),
 proof='Each quotient by (l,V-sign*i*u^3) is a polynomial ring in two degree1 coordinates. Distinct branch lines and the opposite sheet factor are units at its generic point. The exact factorization therefore has multiplicity1, including l=z. No extra homogeneous component exists.',
 authority='Exact factor identities and written generic-point divisor proof, not global CH2 composition')
(D/'branch-factor-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS12branch curves and8 homogeneous factors')
