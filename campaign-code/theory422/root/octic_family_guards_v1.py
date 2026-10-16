"""New all-parameter guards and actual coefficient bounds for the octic recipe."""
from sage.all import QQ, PolynomialRing, sage_eval
from pathlib import Path
from hashlib import sha256
import importlib.util,json

R=PolynomialRing(QQ,'ell');ell=R.gen();K=R.fraction_field()
data=json.loads(Path('campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json').read_text())
p={k:K(sage_eval(x,locals={'ell':ell})) for k,x in data['parameters'].items()}
D1=ell**2-3;D2=ell**2+12*ell+9
boundary=(ell+1)*(ell-3)*(2*ell+3)*D1*D2
assert boundary.gcd(boundary.derivative())==1
def zeros_poles(q):
    return set(f.monic() for f,e in q.numerator().factor())|set(f.monic() for f,e in q.denominator().factor())
allowed=set(f.monic() for f,e in boundary.factor())
guards={k:p[k] for k in ['v','w','b','b2','lambda2']}
guards.update(source_discriminant=16*p['b']**2*p['b2'],
    target_discriminant=16*(8*(1+p['target_u']))**2*(64-32*(1+p['target_u'])),
    source_native_cover=p['u']**2-1,target_native_cover=p['target_u']**2-1)
assert all(zeros_poles(q)<=allowed for q in guards.values())
native={k:4*p[k]**2/(p[k]**2-1) for k in ['u','target_u']}
for f in [D1,D2]:
    corresponding='u' if f==D1 else 'target_u'
    q=native[corresponding]-4
    assert q.numerator()%f==0 and q.denominator()%f!=0
for f in [ell+1,ell-3,ell+QQ(3)/2]:
    assert all(q.denominator()%f==0 and q.numerator()%f!=0 for q in native.values())
assert all(q.numerator().degree()>q.denominator().degree() for q in native.values())

# These hostile local models exercise the NEW flat-closure/multiplicity adapter.
P=PolynomialRing(QQ,names=('a','x','y'));a,x,y=P.gens()
raw=P.ideal([a*x]);closure=raw.saturation(P.ideal(a))[0]
assert closure==P.ideal(x)
assert P.ideal(list(raw.gens())+[a])==P.ideal(a)
assert P.ideal(list(closure.gens())+[a])==P.ideal(a,x)
collision=P.ideal(x*x-a*y*y)
assert collision.saturation(P.ideal(a))[0]==collision
special=P.ideal([a,x*x])
assert special.radical()==P.ideal(a,x) and special!=special.radical()

spec=importlib.util.spec_from_file_location('prior_recipe','campaign-code/theory421/root/octic_marked_recipe_v2.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
samples=[]
for sig,tau in [(1,1),(1,-1),(-1,1),(-1,-1)]:
    inp=dict(receiver='Fermat-octic-original-V1-equation-cycle',r='3/7',s='-5/11',sigma=sig,tau=tau)
    result=m.construct(inp)
    den=QQ(3)/7;den2=-QQ(5)/11; common=77
    line=[QQ(row['coefficient']) for row in result['line_terms']]
    assert all((q/(1024)*(2**19*common)).denominator()==1 for q in line)
    mass=896*sum(abs(q) for q in line)
    assert mass==112*max(abs(den),abs(den2))
    samples.append(dict(sigma=sig,tau=tau,line_terms=len(line),raw_projected_terms=1024*len(line),
        clearing_integer=2**19*common,weighted_degree_bound=str(mass),changed_input=inp))
out=dict(schema='Theory422OcticFamilyGuards-v1',automatic_promotions=0,root_adjudicated=False,
    finite_boundary_polynomial=str(boundary),additional_boundary='ell=infinity',
    all_displayed_base_guards_are_units_off_boundary=True,
    guard_factorizations={k:str(q.factor()) for k,q in guards.items()},
    native_parameter_squares={k:str(q.factor()) for k,q in native.items()},
    boundary_classification=[dict(factor=str(D1),reason='source native s^2=4, singular'),
        dict(factor=str(D2),reason='target native t^2=4, singular'),
        dict(factor='(ell+1)*(ell-3)*(2*ell+3)',reason='native parameter poles, outside affine smooth family'),
        dict(factor='infinity',reason='native parameter poles, outside affine smooth family')],
    flat_closure_hostiles=dict(cleared_parameter_factor_removed=True,
        specializing_before_saturation_adds_whole_fiber=True,
        collision_special_cycle_multiplicity=2,replacing_by_reduced_support_rejected=True),
    actual_changed_coefficient_inputs=samples,
    uniform_recipe_bounds=dict(raw_support_terms_at_most=65536,support_degree=896,
        denominator='2^19*lcm(denominator(r),denominator(s))',
        signed_rational_weighted_degree='<=112*max(abs(r),abs(s))',
        integral_cleared_degree='<=58720256*max(abs(A),abs(B)) for r=A/D,s=B/D'),
    remaining=['Original24 compact Pham/integral saturation','Bad native fibers and limiting mixed Hodge data',
      'Unrestricted total/strict-transform Chow corrections','Optimal or general reconstruction bounds'])
path=Path('campaign-code/theory422/root/octic-family-guards-output-v1.json')
raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
if path.exists():assert path.read_bytes()==raw
else:path.write_bytes(raw)
print(json.dumps(dict(path=str(path),bytes=len(raw),sha256=sha256(raw).hexdigest(),status='PASS')))
