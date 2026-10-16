"""Actual first singular octic fiber: components, contact and local Jacobian length."""
from sage.all import QQ, PolynomialRing, sage_eval
from pathlib import Path
from hashlib import sha256
import json
R=PolynomialRing(QQ,'ell');ell=R.gen();K=R.fraction_field()
p={k:K(sage_eval(v,locals={'ell':ell})) for k,v in json.loads(Path('campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json').read_text())['parameters'].items()}
D=ell*ell-3
t2=4*p['target_u']**2/(p['target_u']**2-1)
assert (t2-4).numerator().gcd(D)==1 and t2.denominator().gcd(D)==1
s2=4*p['u']**2/(p['u']**2-1)
assert (s2-4).numerator()%D==0
F=PolynomialRing(QQ,names=('x','y','z'));x,y,z=F.gens()
for sign in [1,-1]:
    A=x**4+sign*y**4
    assert (z**4-A)*(z**4+A)==z**8-x**8-y**8-2*sign*x**4*y**4
    assert F.ideal(z**4-A,z**4+A)==F.ideal(A,z**4)
L=PolynomialRing(QQ,names=('a','z'));a,z=L.gens()
assert L.ideal(z**4-a,z**4+a).vector_space_dimension()==4
T=PolynomialRing(QQ,'x');x=T.gen()
assert (x**4+1).gcd((x**4+1).derivative())==1

J=PolynomialRing(QQ,names=('a','z','U','V','W'));a,z,U,V,W=J.gens()
samples=[]
for t in [0,1,3]:
    local=a*a-z**8-(W**8-U**8-V**8-t*U**4*V**4)
    jac=J.ideal([local.derivative(q) for q in J.gens()])
    assert jac.dimension()==0 and jac.vector_space_dimension()==2401
    samples.append(dict(target_parameter=t,jacobian_dimension=2401))
bad=a*a-z**8-(W**8-U**8-V**8-2*U**4*V**4)
assert J.ideal([bad.derivative(q) for q in J.gens()]).dimension()==1
out=dict(schema='Theory422OcticFirstBoundary-v1',automatic_promotions=0,root_adjudicated=False,
    boundary='ell^2=3 gives native s^2=4 with finite smooth target t^2!=4',
    source_fiber=dict(components=2,component_degree=4,component_genus=3,
        intersection_points=4,local_intersection_length=4,arithmetic_genus=21),
    fourfold=dict(isolated_singular_points=4,
        local_equation='a^2-z^8-(W^8-U^8-V^8-t*U^4*V^4), t^2!=4',
        weights=[4,1,1,1,1],weighted_degree=8,milnor_number_per_point=2401),
    exact_changed_jacobian_checks=samples,
    hostile=dict(target_t=2,jacobian_locus_dimension=1,isolated_formula_rejected=True),
    guards=['Local Milnor groups are not identified with a sublattice of global H4.',
        'No selected24 specialization, global monodromy, cycle closure or Chow correction computed.',
        'The singular source curve has two reduced quartics, but their intersection has length4 at each point; reduced intersection loses multiplicity.'])
path=Path('campaign-code/theory422/root/octic-boundary-output-v1.json');b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
if path.exists():assert path.read_bytes()==b
else:path.write_bytes(b)
print(json.dumps(dict(path=str(path),bytes=len(b),sha256=sha256(b).hexdigest(),status='PASS')))
