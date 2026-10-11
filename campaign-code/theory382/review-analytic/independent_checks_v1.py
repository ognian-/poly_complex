"""Fresh reconstruction and diagnostic comparisons; not a primary-script replay."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import factorial
import gzip, json, runpy
import mpmath as mp
import sympy as sp
from sage.all import RealIntervalField, QQ, matrix, I

P = Path(__file__).resolve().parent
ROOT = P.parents[2]
A = ROOT / 'campaign-code/theory382/analytic'
mp.mp.dps = 85
R = RealIntervalField(240)
def jread(path):
    return json.loads(path.read_text())
def enc(x):
    return [str(x.lower().exact_rational()), str(x.upper().exact_rational())]
def m(x):
    x = Q(x)
    return mp.mpf(x.numerator) / x.denominator
def contains(interval, value, tolerance=mp.mpf('1e-70')):
    return m(interval[0])-tolerance <= value <= m(interval[1])+tolerance
def pin(path):
    b = path.read_bytes()
    return {'path':str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            'bytes':len(b), 'sha256':sha256(b).hexdigest()}

# Independently verify the entire sealed primary packet and source excerpts.
seal = jread(A/'seal-v1.json')
for p in seal['artifacts']:
    b=(ROOT/p['path']).read_bytes()
    assert len(b)==p['bytes'] and sha256(b).hexdigest()==p['sha256'], p['path']
exposure = jread(A/'literal-source-exposure-v1.json')
source_files={}; span_count=0
for action in exposure:
    for p in action['fresh_literal_source_spans']:
        path=ROOT/p['path'];b=path.read_bytes()
        assert len(b)==p['bytes'] and sha256(b).hexdigest()==p['sha256']
        actual='\n'.join(b.decode().splitlines()[p['start_line']-1:p['end_line']])
        assert actual==p['literal_excerpt'], p['path']
        source_files[p['path']]=p['sha256'];span_count+=1
for s in jread(A/'new-source-exposure-v1.json')['selected_primary_source_spans']:
    p=s['pin'];b=(ROOT/p['path']).read_bytes()
    assert len(b)==p['bytes'] and sha256(b).hexdigest()==p['sha256']
    source_files[p['path']]=p['sha256']

ug=runpy.run_path(str(P/'unequal_gamma_v2.py'))
ug1=runpy.run_path(str(A/'unequal_gamma_v1.py'))

# Enumerate multiindices directly, independently of the implementation's convolution.
def rise(a,k):
    r=Q(1)
    for z in range(k):r*=a+z
    return r
moment_cases=0
for shapes, cs in [([Q(1,2),Q(3,2),Q(2)],[Q(0),Q(1),Q(2)]),
                   ([Q(2,3),Q(5,4)],[Q(3,2),Q(1,7)]),
                   ([Q(1),Q(2),Q(3),Q(4)],[Q(0),Q(1,2),Q(2),Q(4)])]:
    vals=ug1['moments'](shapes,cs,8)
    for k in range(9):
        direct=Q(0)
        for powers in product(range(k+1), repeat=len(shapes)):
            if sum(powers)!=k:continue
            term=Q(factorial(k),1)/rise(sum(shapes),k)
            for ai,ci,ki in zip(shapes,cs,powers):
                term*=rise(ai,ki)*ci**ki/factorial(ki)
            direct+=term
        assert vals[k]==direct
        moment_cases+=1

# Independent beta integrals on changed rates/shapes; enclosures, not quadrature,
# are the certified output. These high precision integrals are diagnostic checks.
gamma=[]
for shape in [('1','1'),('2','3'),('1/2','3/2'),('7/3','5/4')]:
    for rates,g in [(('1','2'),'1'),(('3/2','1/2'),'2'),(('1','1'),'3/2')]:
        d={'schema':'Theory382UnequalGammaInput-v1','shapes':list(shape),'rates':list(rates),
           'total':g,'order':32,'proposal_intervals':None,'uniform_interval':None}
        out=ug['run'](d); assert out['status']=='checked'
        aa,bb=map(m,shape);c=[m(g)*(m(x)-min(map(m,rates))) for x in rates]
        def base(p):return p**(aa-1)*(1-p)**(bb-1)*mp.exp(-c[0]*p-c[1]*(1-p))/mp.beta(aa,bb)
        z=mp.quad(base,[0,mp.mpf('0.5'),1]);mu=mp.quad(lambda p:p*base(p),[0,mp.mpf('0.5'),1])/z
        s2=mp.quad(lambda p:p*p*base(p),[0,mp.mpf('0.5'),1])/z
        assert contains(out['normalizer'],z,mp.mpf('1e-40'))
        assert contains(out['mean_fraction_intervals'][0],mu,mp.mpf('1e-40'))
        assert contains(out['second_fraction_intervals'][0][0],s2,mp.mpf('1e-40'))
        assert contains(out['unshifted_log_partition_rate_hessian_intervals'][0][0],m(g)**2*(s2-mu*mu),mp.mpf('1e-40'))
        gamma.append({'shapes':list(shape),'rates':list(rates),'total':g,'normalizer':str(z),'mean':str(mu)})

# The v1 guard bypass is frozen as evidence, and the versioned adapter rejects it.
stop=jread(A/'unequal-normalizer-stop-input-v1.json')
invalid=[]
for key,val in [('proposal_intervals','bad'),('proposal_intervals',[[True,'1']]*len(stop['shapes'])),
                ('proposal_intervals',[['0','0']]*len(stop['shapes'])),('uniform_interval',['2','3']),
                ('uniform_interval',None),('uniform_interval',[False,'1'])]:
    d=dict(stop);d[key]=val
    assert ug1['run'](d)['status']=='budget-stop-normalizer-unresolved'
    try:ug['run'](d)
    except ValueError:pass
    else:raise AssertionError('guard bypass remains')
    invalid.append({'field':key,'value':val})
assert ug['run'](stop)['status']=='budget-stop-normalizer-unresolved'

# Symbolic first and second variations, followed by fresh directed root isolation.
x=sp.symbols('x',positive=True);b=(3-x)/2
D=(x*sp.log(x)+2*b*sp.log(b))/3;J=-(sp.log(x)+2*sp.log(b))/3
H=(1/b-1/x)*D-J*sp.log(x/b)
# All logarithm arguments are positive on the retained domain 0<x<3.
assert sp.simplify(sp.expand_log(H-3*(sp.diff(J,x)*D-J*sp.diff(D,x)),force=True))==0
assert sp.simplify(sp.expand_log(sp.diff(H,x)-3*(sp.diff(J,x,2)*D-J*sp.diff(D,x,2)),force=True))==0
def scalar(z):
    z=R(QQ(z.numerator)/z.denominator) if isinstance(z,Q) else z
    w=(3-z)/2;dd=(z*z.log()+2*w*w.log())/3;jj=-(z.log()+2*w.log())/3
    h=(1/w-1/z)*dd-jj*(z/w).log();hp=(1/z**2+1/(2*w**2))*dd-jj*(1/z+1/(2*w))
    ratio=1+jj/dd;s1=(1/z+2/w)/3;s2=((z-1)/z**2+2*(w-1)/w**2)/3
    return h,hp,ratio,(ratio+s2/s1)/2,1+1/w-ratio
lo,hi=Q(1497,1000),Q(1499,1000)
for _ in range(48):
    mid=(lo+hi)/2
    if scalar(mid)[0].upper()<0:lo=mid
    elif scalar(mid)[0].lower()>0:hi=mid
    else:break
br=R(R(QQ(lo.numerator)/lo.denominator).lower(),R(QQ(hi.numerator)/hi.denominator).upper())
sv=scalar(br)
assert sv[1].lower()>0 and sv[4].lower()>0
old=jread(A/'exact-primary-checks-v1.json')['scalar_critical_bracket']
assert Q(old[0])<lo<hi<Q(old[1])
C=Q(3724,3721);qray=18*C*C
psi=lambda s:mp.quad(lambda y:mp.exp(-y)*mp.log1p(mp.mpf(3)*m(s)/(4*y*y))/2,[0,1,mp.inf])
num,den=psi(qray),psi(Q(300));ar=jread(A/'actual-angular-descent-v1.json')
assert contains(ar['Psi_Rayleigh_upper_enclosure'],num)
assert contains(ar['Psi_3q_enclosure'],den)
assert num/den<mp.mpf('0.589')<m(enc(sv[3])[0])

# Pauli obstruction is an exact spectrum and direction-square calculation.
s1=matrix([[0,1],[1,0]]);s2=matrix([[0,-I],[I,0]])
cliff=s1.tensor_product(s1)+s2.tensor_product(s2)
assert cliff.charpoly().list()==[0,0,-4,0,1]
for p,q0 in [(Q(1),Q(0)),(Q(3,5),Q(4,5)),(Q(5,13),Q(-12,13))]:
    assert ((QQ(p.numerator)/p.denominator)*s1+(QQ(q0.numerator)/q0.denominator)*s2)**2==matrix.identity(2)

# Direct positive-series checks on changed parameters including every boundary regime.
rc=runpy.run_path(str(A/'radial_correlation_v1.py'));radial=[]
for av in ['1/2','1','3/2','2','3','7/3']:
    for bv,tv in [('1','1/4'),('7/3','1/8'),('1','4')]:
        d={'schema':'Theory382RadialCorrelationInput-v1','shape':av,'rate':bv,'time':tv,'terms':256}
        o=rc['run'](d);avv=m(av);e=mp.expm1(m(bv)*m(tv))
        v=avv*mp.quad(lambda z:z**avv/(z+e),[0,1])
        assert contains(o['normalized_correlation'],v)
        radial.append({'shape':av,'rate':bv,'time':tv,'integral':str(v),'interval':o['normalized_correlation']})

# Fractional coefficients from independent rescaling, including logarithmic cases.
short=[]
for av in ['1/2','1','3/2','2','3']:
    a=m(av);t=mp.mpf('1e-10');e=mp.expm1(t)
    f=a*mp.quad(lambda z:z**a/(z+e),[0,e,1])
    if a<1:ratio=(1-f)/t**a;target=a*mp.pi/mp.sin(mp.pi*a)
    elif a==1:ratio=(1-f)/(t*mp.log(1/t));target=1
    elif a<2:ratio=(f-1+a*t/(a-1))/t**a;target=a*mp.pi/mp.sin(mp.pi*(a-1))
    elif a==2:ratio=(f-1+2*t)/(t*t*mp.log(1/t));target=2
    else:ratio=2*(f-1+a*t/(a-1))/(t*t);target=a*a/((a-1)*(a-2))
    assert abs(ratio/target-1)<mp.mpf('0.03')
    short.append({'shape':av,'scaled_difference':str(ratio),'target':str(target)})

# Fixed-lattice geometric volume and physical-time derivatives are exact identities.
h,c=sp.symbols('h c',positive=True)
assert sp.simplify(sp.diff(h**3,h)*4/h**2-12)==0
assert sp.simplify(sp.diff(c/h,h)*4/h**2+4*c/h**4)==0
assert sp.simplify(sp.diff(-4*c/h**4,h)*4/h**2-64*c/h**7)==0
# Integral comparison coefficient: multiplicity 2n and spacing 4 pi n/h.
u,n=sp.symbols('u n',positive=True)
raw=2*n*(h/(4*sp.pi*n))*(sp.pi**2*h*n*n)**(1-u/2)/(u/2-1)
expected=sp.pi**(1-u)*h**(2-u/2)*n**(2-u)/(u-2)
assert sp.simplify(raw/expected-1)==0

# Gamma modulus and the derived tail dominate independent improper integrals.
mellin=[]
for T in [2,4,8,16]:
    k=mp.pi/2
    bnd=mp.sqrt(2*mp.pi)*mp.exp(-k*T)/(mp.pi*mp.sqrt(1-mp.exp(-2*mp.pi*T)))*(mp.sqrt(T)/k+1/(2*mp.sqrt(T)*k*k))
    actual=mp.quad(lambda y:mp.sqrt(mp.pi*y/mp.sinh(mp.pi*y)),[T,mp.inf])/mp.pi
    assert actual<bnd
    assert abs(abs(mp.gamma(1+1j*T))**2-mp.pi*T/mp.sinh(mp.pi*T))<mp.mpf('1e-70')
    mellin.append({'T':T,'independent_modulus_tail':str(actual),'analytic_bound':str(bnd)})

# Actual original-law Stein jet: independent improper integral, then literal two legs.
st=runpy.run_path(str(A/'two_leg_stein_v1.py'));stein=[]
for name in ['stein-positive-input-v1.json','stein-changed-input-v1.json']:
    d=jread(A/name);o=st['run'](d);clock=m(d['clock']);cs=list(map(m,d['observers']))
    ks=[clock*mp.quad(lambda z:mp.exp(-z)/(cc+mp.mpf(4)*z*z/3)/2,[0,1,mp.inf]) for cc in cs]
    def rows(xs):return [[(m(xx)-kk)*mp.exp(-cc*m(xx)) for cc,kk in zip(cs,ks)] for xx in xs]
    l,r=rows(d['left_samples']),rows(d['right_samples'])
    lm=[sum(row[i] for row in l)/len(l) for i in range(len(cs))]
    rm=[sum(row[i] for row in r)/len(r) for i in range(len(cs))]
    cross=sum(a*b for a,b in zip(lm,rm));diag=sum(sum(v*v for v in row) for row in l)/len(l)
    assert contains(o['two_leg_cross_statistic'],cross)
    assert contains(o['same_sample_diagonal_average'],diag)
    stein.append({'input':name,'cross':str(cross),'diagonal':str(diag)})

# Full continuity conservation and literal-action correspondence, not sample coverage.
assigned=json.loads(gzip.decompress((A/'assigned-payload-v1.json.gz').read_bytes()))
bindings=json.loads(gzip.decompress((A/'actual-binding-probes-v1.json.gz').read_bytes()))
facets=jread(A/'actual-facet-probes-v1.json');groups=jread(A/'actual-guard-probe-groups-v1.json')
parents=jread(A/'actual-parent-probes-v1.json');actions=jread(A/'actual-source-action-probes-v1.json')
key=lambda z:(z['commitment_id'],z['facet_id'])
assert {key(z) for z in bindings}=={key(z) for z in assigned['incidences']}
assert len(bindings)==len({key(z) for z in bindings})==953
assert len(facets)==len({z['facet_id'] for z in facets})==258
assert sorted(i for g in groups for i in g['facet_indices'])==list(range(258))
assert {x['commitment_id'] for x in parents}=={x['commitment_id'] for x in assigned['questions']}
assert len(parents)==17 and len(groups)==44 and len(actions)==12
assert {x['inventory_ordinal'] for x in actions}=={x['inventory_ordinal'] for x in assigned['source_actions']}
for original,new in zip(assigned['incidences'],bindings):
    assert key(original)==key(new)
    assert original['all_context_refs']==new['full_historical_context_refs']
    assert original['latest_receiver']['latest_root_review_qualifications']==new['inherited_review_qualifications']
    assert original['latest_receiver']['completed_partial_clauses_as_inputs']==new['completed_clauses_consumed_as_inputs']
    assert not new['original_binding_closed']

result={'schema':'Theory382AnalyticIndependentChecks-v1','status':'PASS',
 'primary_seal':pin(A/'seal-v1.json'),'sealed_artifacts_verified':len(seal['artifacts']),
 'source_files_verified':source_files,'literal_source_spans_verified':span_count,
 'exact_Dirichlet_multinomial_moment_cases':moment_cases,'changed_conditional_beta_integrals':gamma,
 'v1_guard_bypass_reproduced_and_v2_rejected':invalid,
 'RDIC_independent_critical_bracket':[str(lo),str(hi)],'RDIC_critical_derivative':enc(sv[1]),
 'RDIC_angular_threshold':enc(sv[3]),'RDIC_ancillary_ascent_factor':enc(sv[4]),
 'actual_original_angular_ratio_diagnostic':str(num/den),'angular_instance':{'epsilon':'1/4','q':100},
 'Pauli_Clifford_eigenvalues':[-2,0,0,2],'operator_direction_norm':1,
 'radial_independent_integrals':radial,'radial_boundary_asymptotic_diagnostics':short,
 'contact_ODE_and_central_integral_coefficient':'symbolic identities PASS',
 'Gamma_modulus_and_Mellin_tail_checks':mellin,'actual_two_leg_statistics':stein,
 'complete_coverage':{'parents':17,'facets':258,'bindings':953,'application_families':44,'literal_actions':12},
 'diagnostic_quadrature_is_not_formal_proof':True,'native_ports':0,'automatic_promotions':0}
(P/'independent-checks-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','sealed_artifacts':len(seal['artifacts']),'moment_cases':moment_cases,
                  'Gamma_cases':len(gamma),'radial_cases':len(radial),'coverage':result['complete_coverage']},indent=2))
