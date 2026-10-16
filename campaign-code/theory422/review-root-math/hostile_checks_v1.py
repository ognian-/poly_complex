from sage.all import QQ, EllipticCurve, PolynomialRing
from pathlib import Path
from hashlib import sha256
import importlib.util,json
P=Path('campaign-code/theory422/review-root-math')
E=EllipticCurve(QQ,[0,-QQ(5)/4,0,QQ(1)/4,0])
phi=E.isogeny(E(0,0))
assert phi.degree()==2 and phi.codomain().j_invariant()!=E.j_invariant()
# Three exact bad differentials, using independently verified valuations.
bad=[dict(form='h*dv/w',place='P',order=3*(-1)+2),
     dict(form='h*s^2*dv/w',place='B',order=3*(-QQ(4)/3)+2),
     dict(form='h*s*v*dv/w',place='I',order=-1+1-1)]
assert all(x['order']<0 for x in bad)
for x in bad:x['order']=int(x['order'])
R=PolynomialRing(QQ,names=('a','x','y'));a,x,y=R.gens()
assert R.ideal(a*x).saturation(R.ideal(a))[0]==R.ideal(x)
collision=R.ideal(x*x-a*y*y)
assert collision.saturation(R.ideal(a))[0]==collision
assert R.ideal(a,x*x)!=R.ideal(a,x)

def module(path):
    s=importlib.util.spec_from_file_location(path,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ns=module('campaign-code/theory422/root/ns_differential_recipe_v1.py')
oc=module('campaign-code/theory422/root/octic_family_recipe_v1.py')
ns_base=dict(receiver=ns.RECEIVER,epsilon=1,j=1,k=0,coefficients=['1','0','0','0'])
oc_base=dict(receiver=oc.RECEIVER,r='1',s='0',sigma=1,tau=1)
rejects=[]
for name,m,tests in [('NS',ns,[dict(ns_base,epsilon=1.0),dict(ns_base,j=True),dict(ns_base,coefficients=['1/1','0','0','0']),dict(ns_base,receiver='C25')]),
                     ('octic',oc,[dict(oc_base,receiver='full-rank24-integral-Hodge'),dict(oc_base,tau=0),dict(oc_base,r='-0'),dict(oc_base,ell='-1')])]:
    for inp in tests:
        try:m.construct(inp)
        except ValueError:rejects.append(dict(service=name,input=inp));continue
        raise AssertionError(inp)
out=dict(schema='Theory422RootMathIndependentHostiles-v1',automatic_promotions=0,
    wrong_compact_forms=bad,
    unequal_j_does_not_prove_nonisogeny=dict(source_j=str(E.j_invariant()),target_j=str(phi.codomain().j_invariant()),actual_isogeny_degree=2),
    premature_specialization_adds_fiber=True,reducing_special_ideal_erases_double_cycle=True,
    service_rejections=rejects,status='PASS')
raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();p=P/'hostile-checks-output-v1.json';p.write_bytes(raw)
print(json.dumps(dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest(),status='PASS')))
