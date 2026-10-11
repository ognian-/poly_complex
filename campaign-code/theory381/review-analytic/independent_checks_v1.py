"""Independent analytic checks; does not invoke author's exact-check script."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import hashlib, json, gzip
from sage.all import QQ, RealIntervalField, PolynomialRing, matrix
import mpmath as mp

P=Path(__file__).resolve().parent
ROOT=P.parents[2]
A=ROOT/'campaign-code/theory381/analytic'
R=RealIntervalField(220)
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
checks={}

# All frozen author bytes and primary source dependencies really exist unchanged.
seal=json.loads((A/'seal-v1.json').read_text())
for pin in seal['artifacts']:
    b=(ROOT/pin['path']).read_bytes()
    assert len(b)==pin['bytes'] and hashlib.sha256(b).hexdigest()==pin['sha256']
sources=json.loads((A/'new-source-exposure-v1.json').read_text())['selected_primary_sources']
for pin in sources:
    b=(ROOT/pin['path']).read_bytes()
    assert len(b)==pin['bytes'] and hashlib.sha256(b).hexdigest()==pin['sha256']
exposures=json.loads((A/'literal-source-exposure-v1.json').read_text())
anchors=0
for row in exposures:
    for read in row['fresh_literal_reads']:
        b=(ROOT/read['path']).read_bytes()
        assert hashlib.sha256(b).hexdigest()==read['sha256']
        excerpt='\n'.join(b.decode().splitlines()[read['start_line']-1:read['end_line']])
        assert excerpt.strip()==read['literal_excerpt'].strip()
        anchors+=1
checks['frozen_evidence']={'author_artifacts':len(seal['artifacts']),'selected_primary_sources':len(sources),'verified_fresh_literal_excerpts':anchors}

# Independent simplex density change-of-variables and normalization envelope.
S=PolynomialRing(QQ,names='s,p,q');s,p,q=S.gens()
ys=[s*p,s*q,s*(1-p-q)]
assert matrix(S,[[z.derivative(v) for v in S.gens()] for z in ys]).det()==s*s
normalization_cases=0
for low in product([Q(1,10),Q(1,3),Q(2)],repeat=3):
    widths=[Q(1,100),Q(1,50),Q(1,25)]
    mid=[l+w/2 for l,w in zip(low,widths)]
    for choose in product([0,Q(1,3),1],repeat=3):
        actual=[l+c*w for l,c,w in zip(low,choose,widths)]
        T=sum(mid);total=sum(actual);eta=sum(low);W=sum(widths)
        err=sum(abs(x/T-y/total) for x,y in zip(mid,actual))
        assert err<=W/eta
        normalization_cases+=1
checks['Gamma_bridge']={'jacobian':'s^2 in three components','exact_normalization_envelope_cases':normalization_cases,'observer_qualification':'Zero fallback requires ambient nonnegative-domain observer. For simplex-only observers use a fixed simplex fallback g e1; same bounded-observer estimate.','unequal_rate_density':'exp(-g sum b_i p_i) times Dirichlet weight; not admitted by common-rate CLI'}

# Directed log interval reconstruction and actual ancillary pinching matrix.
def quotient(a):
    b=(3-a)/2; D=(a*a.log()+2*b*b.log())/3; J=-(a.log()+2*b.log())/3
    return 1+J/D
new=quotient(R(QQ(749)/500));old=quotient(R(QQ(3)/2))
assert new.upper()<old.lower() and new.upper()<R(QQ(196164915)/100000000).lower()
anc=[]
for e in [QQ(1)/10,QQ(1)/5,QQ(3)/20]:
    sigma=matrix(QQ,9,9,lambda i,j:QQ(i+1)/5 if i==j else 0)
    rho=matrix(QQ,sigma);rho[0,4]=e;rho[4,0]=e
    assert rho.trace()==9 and (rho*sigma-sigma*rho)[0,4]!=0
    pinched=matrix(QQ,9,9,lambda i,j:rho[i,j] if i//3==j//3 else 0)
    assert pinched==sigma
    a=R(QQ(1)/5);d=R(1);ee=R(e);gap=((a-d)**2+4*ee**2).sqrt()
    plus=(a+d+gap)/2;minus=(a+d-gap)/2
    D=(plus*plus.log()+minus*minus.log()-a*a.log())/9
    I=2*ee*ee/gap*(plus/minus).log()/9
    assert minus.lower()>0 and D.lower()>0 and I.lower()>0
    anc.append({'epsilon':str(e),'R':enc(I/D),'noncommuting':True,'pinching_exact':True})
checks['RDIC']={'new_interval':enc(new),'old_interval':enc(old),'strict_improvement':True,'independent_ancillary_inputs':anc,'scope':'variational upper family only; no optimum or complete angular lower bound'}

# Generate ordinary jets via coefficient extraction, with changed chart units.
J=PolynomialRing(QQ,names='t,w,v,z,a,c,b,d');t,w,v,z,a,c,b,d=J.gens()
T=PolynomialRing(J,'e');e=T.gen()
tt=t+v*e+a*e**2/2+b*e**3/6;ww=w+z*e+c*e**2/2+d*e**3/6
jet=lambda f:[f[i]*[1,1,2,6][i] for i in range(4)]
transport=jet(tt*ww)
assert transport==[t*w,t*z+w*v,t*c+w*a+2*v*z,t*d+w*b+3*(v*c+a*z)]
assert jet(tt*(ww+12*tt**2))==jet(tt*ww+12*tt**3)
Q3=lambda x:x**3
B=lambda x,y:Q3(x+y)-Q3(x-y)-2*Q3(y)
C=lambda x,y,z:Q3(x+y+z)-Q3(x+y)-Q3(x+z)-Q3(y+z)+Q3(x)+Q3(y)+Q3(z)
assert B(t,v)==6*t*t*v and C(t,v,a)==6*t*v*a
shift=jet(12*tt**3)
assert shift[3]==72*Q3(v)+36*C(t,v,a)+6*B(t,b)
# Native unscaled multiplication does not follow from this particular lowering.
checks['full_EML']={'full_overlap':list(map(str,transport)),'transported_shear':list(map(str,shift)),'Q_B_C_identities':True,'restricted_macro_cubic_coefficient_144_divisibility':12%144!=0,'remaining':'unscaled overlap multiplication, inverse 1/t, actual derivative registers and global domains'}

# Independent clock generator test using moment covariations, including boundary.
from sage.all import SR,var
x,y,ss,pp=var('x y ss pp');alpha=SR(QQ(3)/4);beta=SR(QQ(5)/4);rate=SR(QQ(7)/3)
count=0
for m,n in [(0,1),(0,2),(1,3),(2,1),(3,2),(2,4)]:
    f=ss**m*pp**n;h=f.subs({ss:x+y,pp:x/(x+y)})
    lhs=x*h.diff(x,2)+y*h.diff(y,2)+(alpha-rate*x)*h.diff(x)+(beta-rate*y)*h.diff(y)
    rhs=ss*f.diff(ss,2)+(alpha+beta-rate*ss)*f.diff(ss)+(pp*(1-pp)*f.diff(pp,2)+(alpha-(alpha+beta)*pp)*f.diff(pp))/ss
    assert (lhs-rhs.subs({ss:x+y,pp:x/(x+y)})).simplify_full()==0
    count+=1
checks['radial_clock']={'changed_exact_generator_tests':count,'total_shape':'2','boundary_lower_bound':'E[S^-2; epsilon<S<1] >= b^2 exp(-b) log(1/epsilon)','spectral_convention':'C(2t)-2C(t)+C(0), divided by t^2, tends to infinity; C prime at zero remains finite','strict_Jensen_guard':'A>1, stationary nondegenerate CIR; clock not deterministic or stationary'}

# Compare all author's original-law Laplace jets to an independent high-precision
# improper quadrature. This numerical comparison is diagnostic; the interval
# certificate derives from the separately reconstructed analytic remainder bounds.
mp.mp.dps=65
quad=[]
for name in ['stein-positive','stein-changed']:
    out=json.loads((A/(name+'-output-v1.json')).read_text())
    u=mp.mpf(str(Q(out['clock']).numerator))/Q(out['clock']).denominator
    for row in out['laplace_jets']:
        rat=Q(row['s']);sv=mp.mpf(rat.numerator)/rat.denominator
        actual=[u/2*mp.quad(lambda x:mp.exp(-x)*mp.log(1+3*sv/(4*x*x)),[0,1,mp.inf]),u/2*mp.quad(lambda x:mp.exp(-x)/(sv+4*x*x/3),[0,1,mp.inf]),u/2*mp.quad(lambda x:mp.exp(-x)/(sv+4*x*x/3)**2,[0,1,mp.inf])]
        for key,val in zip(['u_Psi','k','minus_k_prime'],actual):
            l,h=map(Q,row[key]);lo=mp.mpf(l.numerator)/l.denominator;hi=mp.mpf(h.numerator)/h.denominator
            assert lo<val<hi
        quad.append({'input':name,'s':row['s'],'three_independent_values_inside_certified_intervals':True})
checks['original_Gram']={'independent_improper_quadrature':quad,'numerical_comparison_is_not_proof':True,'analytic_low_tail':'epsilon*(log(1+A/epsilon^2)+2)/2','analytic_Mellin':'Psi(s)~pi sqrt(3s)/4 at zero; Psi(s)=0.5 log(3s/4)+gamma+o(1) at infinity','maximal_absolute_strip':'1-u/2<Re(z)<3/2, both endpoints diverge'}

# Coverage is an exact incidence audit; mathematical review remains by shared
# application families, never 953 independent discoveries.
payload=json.loads(gzip.decompress((A/'assigned-payload-v1.json.gz').read_bytes()))
bindings=json.loads(gzip.decompress((A/'actual-binding-probes-v1.json.gz').read_bytes()))
facets=json.loads((A/'actual-facet-probes-v1.json').read_text())
families=json.loads((A/'actual-guard-probe-groups-v1.json').read_text())
actions=json.loads((A/'actual-source-action-probes-v1.json').read_text())
key=lambda r:(r['commitment_id'],r['facet_id'])
assert len(bindings)==953 and len({key(r) for r in bindings})==953
assert {key(r) for r in bindings}=={key(r) for r in payload['incidences']}
assert len(facets)==258 and len({r['facet_id'] for r in facets})==258
assert {r['facet_id'] for r in facets}=={r['facet_id'] for r in bindings}
assert len(families)==44 and len({r['probe_id'] for r in families})==44
assert {r['probe_id'] for r in bindings}<={r['probe_id'] for r in families}
assert all(r['actual_new_receiver_pass'] and r['exact_remaining_operand'] and r['full_historical_context_refs'] and not r['original_binding_closed'] and not r['root_adjudicated'] for r in bindings)
assert {r['inventory_ordinal'] for r in actions}=={r['inventory_ordinal'] for r in payload['source_actions']}
checks['coverage']={'bindings':len(bindings),'facets':len(facets),'families':len(families),'parents':len(payload['questions']),'literal_source_actions':len(actions),'completed_whole_inputs':len(payload['completed_local_inputs']),'new380_scoped_inputs':len(payload['new_completed_scoped_clause_inputs']),'all_original_bindings_pending':True,'exact_incidence_conservation':True}
checks['status']='PASS'
checks['automatic_promotions']=0
(P/'independent-checks-v1.json').write_text(json.dumps(checks,indent=2)+'\n')
print('PASS independent analytic constructions, pinned sources and complete coverage')
