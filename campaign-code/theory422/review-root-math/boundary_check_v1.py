from sage.all import QQ,PolynomialRing
from pathlib import Path
from hashlib import sha256
import json
R=PolynomialRing(QQ,'ell');ell=R.gen();K=R.fraction_field();D=ell**2-3
u=K(-(ell**2-2*ell-5)*(ell**2+2*ell+3)/D**2)
ut=K((ell**2-42*ell-45)*(ell**2+2*ell+3)/(ell**2+12*ell+9)**2)
tsq=4*ut*ut/(ut*ut-1)
target_residue=(tsq.numerator()*tsq.denominator().inverse_mod(D))%D
assert (target_residue-4).gcd(D)==1
assert ((4*u*u/(u*u-1))-4).numerator()%D==0
J=PolynomialRing(QQ,names=('a','z','u','v','w'));a,z,u,v,w=J.gens()
# A new parameter beyond the candidate's 0,1,3 list.
t=QQ(5)/2
f=a*a-z**8-w**8+u**8+v**8+t*u**4*v**4
I=J.ideal([f.derivative(q) for q in J.gens()])
assert I.dimension()==0 and I.vector_space_dimension()==2401
# A changed hostile at t=-2, beyond the candidate's t=2.
f=a*a-z**8-w**8+u**8+v**8-2*u**4*v**4
bad=J.ideal([f.derivative(q) for q in J.gens()])
assert bad.dimension()==1
out=dict(schema='Theory422IndependentOcticBoundaryCheck-v1',automatic_promotions=0,
    target_parameter_square_mod_ell2_minus3=str(target_residue),
    new_target_parameter='5/2',jacobian_length=2401,
    changed_hostile_target_parameter=-2,jacobian_dimension=1,status='PASS')
p=Path('campaign-code/theory422/review-root-math/boundary-check-output-v1.json')
b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();p.write_bytes(b)
print(json.dumps(dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest(),status='PASS')))
