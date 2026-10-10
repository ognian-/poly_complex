"""Fresh independent finite reconstruction; no campaign authority mutations."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import hashlib, json, gzip, math

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
receipts=[]
def pin(rel):
    p=ROOT/rel; raw=p.read_bytes()
    return dict(path=rel, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
def record(name, data): receipts.append(dict(name=name, data=data, authority='independently reconstructed exact finite receipt'))

# Free-word trace from recursive right-multiplication of the represented word.
# This tests the new maps, rather than executing the lane's script.
trace_count=Counter()
for k,i,j,l in product(range(7), repeat=4):
    word=()
    for letter in [-k-1,i+1,-j-1,l+1]:
        word=word[:-1] if word and word[-1]==-letter else word+(letter,)
    value=int(not word and i-k+l-j==0)
    assert value==int((k==i and j==l) or (k==l and i==j))
    trace_count[value]+=1
record('free-word compression cancellation',dict(tests=2401, trace_one=trace_count[1], trace_zero=trace_count[0], RS='scalar_diagonal + offdiagonal/7'))

# Reconstruct Weyl operators by their action on basis labels. The trace is
# computed in Z[omega], represented by 1,omega and omega^2=-1-omega.
labels=list(product(range(3), repeat=4))
vs=[(a,b,(a*a-b*b)%3,2*a*b%3) for a,b in list(product(range(3),repeat=2))[:7]]
ds=[(1,0,0,0) if i==1 else (0,0,0,0) for i in range(7)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def plus(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
def minus(a,b):return tuple((x-y)%3 for x,y in zip(a,b))
def apply(i,star,a,phase):
    if star:
        b=minus(a,vs[i]); return b,(phase-dot(ds[i],b))%3
    return plus(a,vs[i]),(phase+dot(ds[i],a))%3
def trace(operations):
    counts=[0,0,0]
    for alpha in labels:
        a=alpha;phase=0
        for i,star in operations:a,phase=apply(i,star,a,phase)
        if a==alpha:counts[phase]+=1
    return (Q(counts[0]-counts[2],81),Q(counts[1]-counts[2],81))
diffs=[minus(vs[i],vs[j]) for i,j in product(range(7),repeat=2) if i!=j]
assert len(set(diffs))==42 and (0,0,0,0) not in diffs
for i in range(7):assert trace([(i,True),(i,False)])==(Q(1),Q(0))
for k,i,j,l in product(range(7),repeat=4):
    val=trace([(l,False),(j,True),(i,False),(k,True)])
    assert val==(Q(int((k==i and j==l) or (k==l and i==j))),Q(0))
for alpha in labels:
    b,p=apply(3,False,alpha,0);b,p=apply(1,False,b,p)
    c,q=apply(1,False,alpha,0);c,q=apply(3,False,c,q)
    assert b==c and (p-q)%3==1
for i,j in product(range(7),repeat=2):
    for alpha in labels:
        a,ph=apply(j,True,alpha,0);a,ph=apply(i,False,a,ph)
        assert (a==alpha)==(i==j)
record('actual81 cyclotomic trace and expectation squares',dict(vs=vs, ordered_distinct_differences=42, trace_tests=2401, expectation_entry_tests=49*81, noncommuting_phase='omega', normality_proved_in_written_review=True))

phase_tests=0
for i,(v,d) in enumerate(zip(vs,ds)):
    for alpha,g in product(labels,repeat=2):
        b,ph=apply(i,False,alpha,0)
        assert (ph+dot(b,g))%3==(dot(v,g)+dot(alpha,plus(g,d)))%3
        b,ph=apply(i,True,alpha,0)
        assert (ph+dot(b,g))%3==(dot(v,d)-dot(v,g)+dot(alpha,minus(g,d)))%3
        phase_tests+=2
seams=[(-v)%3 for v in vs[1][:3]]
assert seams==[0,2,1]
record('literal Fourier action and actual angular seams',dict(phase_tests=phase_tests, adjoint='omega^(v.d) M_-v lambda_d', U1star_seams=seams, seam_references='Theory361 root-crossed-carrier proof, angular axes1-3 only'))

# Independent determinant via exact elimination, rather than the lane's CAS.
matrix=[[Q(1) if i==j else Q(1,2) for j in range(6)]for i in range(6)]
det=Q(1)
for k in range(6):
    pivot=matrix[k][k];assert pivot;det*=pivot
    for i in range(k+1,6):
        ratio=matrix[i][k]/pivot
        for j in range(k,6):matrix[i][j]-=ratio*matrix[k][j]
assert det==Q(7,64)
record('equal-distance Gram obstruction',dict(rank=6, ambient_dimension=3, determinant=str(det), eigenvalues=['7/2','1/2 x5']))

g_at0=[Q(2),Q(3)];g_atend=[Q(17,16),Q(18,16)]
assert g_at0[1]/g_at0[0]==Q(3,2)
assert g_atend[1]/g_atend[0]==Q(18,17)
assert (Q(1,3)-Q(1,2))/4==Q(-1,24)
record('graph coefficients and Neumann witness',dict(metric_ratio=['18/17','3/2'], form_ratio=['2/3','17/18'], generator_defect_over_pi_squared='-1/24', normalization_order_factor='sqrt(17/12)'))

rho=[Q(0),Q(1,8),Q(3,8),Q(7,2)];K=Q(2)
t=sum(max(x-K,Q(0))for x in rho)/4
alpha=[min(x,K)/(1-t)for x in rho];beta=[max(x-K,Q(0))/t for x in rho]
assert t==Q(3,8) and sum(alpha)/4==sum(beta)/4==1
assert all(x==(1-t)*a+t*b for x,a,b in zip(rho,alpha,beta))
record('tail split with zero spectral values',dict(t=str(t),alpha=list(map(str,alpha)),beta=list(map(str,beta)), M=str(K/(1-t)), analytic_entropy_claim_verified_by_finite_check=False))

# Source-independent exact reconstruction of all supplied parameter arithmetic.
p=ROOT/'campaign-code/theory370/root/EML-Gamma-rational-parameter-certificates-v1.json'
cert=json.loads(p.read_text());case_receipts=[]
for row in cert['cases']:
    a,b=map(Q,row['interval']);delta=Q(row['delta']);eps=Q(row['epsilon']);T=row['T'];n=row['n']
    D=a.denominator;A=a.numerator
    power=eps.denominator.bit_length()-1
    assert eps.numerator==1 and eps.denominator==2**power and power%D==0
    k=power//D;m0=max(math.ceil(1-a),0);m1=max(math.ceil(b-1),0)
    lower=Q(1,2**(A*k))/a; upper=Q(2*T**m1,2**T)
    Lplus=eps**(-m0)*T**m1*(1+max(abs(a-1),abs(b-1))/eps)
    quad=Lplus*(T-eps)**2/(2*n);total=lower+upper+quad
    assert T>=max(1,2*max(b-1,0)) and T>max(b-1,0)
    assert lower<delta/3 and upper<delta/3 and quad<=delta/3 and total<delta
    assert lower==Q(row['lower_tail']) and upper==Q(row['upper_tail_rational'])
    assert Lplus==Q(row['Lplus']) and quad==Q(row['quadrature_bound']) and total==Q(row['total_bound'])
    case_receipts.append(dict(interval=row['interval'],delta=str(delta),total_bound=str(total),n=n,quadrature_executed=False))
record('nine rational Gamma schedules',dict(cases=case_receipts,Gamma_oracle_calls=0,DAG_execution=False))

# Covolume and central coefficient from the actual labelled central spectrum.
# 2n * integral_(j>=0) [pi² h n² + (4pi n/h)(j+1/2)]^-p dj
# = h^(2-p) pi^(1-2p) n^(2-2p)/(2(p-1)).
record('contact full-multiplicity scaling',dict(base_covolume='1/h',central_coefficient='c_u*pi^(1-u)/(u-2)*zeta(u-2)', central_h_power='2-u/2',crossover_mass='[c_3/(pi^2*d)]/[A_3+c_3/(pi^2*d)]', right_minus_left_raw_gap_jump='-2*pi^2',right_minus_left_normalized_weight_jump='+2*pi^2*u*Psi_prime(gap)*q_u(gap)/Z'))
receipts[-1]['authority']='independent written scaling reconstruction; not computational verification of an asymptotic theorem'

# Exhaustive structural retention checks. Mathematical applicability is separate.
def read(rel):
    p=ROOT/rel
    return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else p.open())
ass=read('campaign-code/theory370/root/assignment-analytic-v1.json')
fac=read('campaign-code/theory370/analytic/individual129-feedback-v1.json.gz')['facets']
inc=read('campaign-code/theory370/analytic/all434-parent-facet-feedback-v1.json.gz')['receiver_incidence_feedback']
acts=read('campaign-code/theory370/analytic/all12-source-action-feedback-v1.json')['source_action_feedback']
assert [f['facet_id']for f in fac]==ass['facets']
assert [i['full_original_incidence']for i in inc]==ass['incidences']
assert [a['full_original_action']for a in acts]==ass['source_actions']
assert len(fac)==129 and len(inc)==434 and len(acts)==12
assert all(not i['actual_original_pair_completion'] for i in inc)
record('coverage exact-object preservation',dict(facets=129,bindings=434,source_actions=12,facets_marked_prospective=sum(f['proof_component']=='prospective'for f in fac),original_targets_closed=0,mathematical_substantiveness_not_implied_by_counts=True))

inputs=[
'campaign-code/theory370/analytic/advisory-v1.json',
'campaign-code/theory370/analytic/receiver-proofs-v1.md',
'campaign-code/theory370/analytic/exact-controls-v1.json',
'campaign-code/theory370/analytic/sources/petz1985-page4-literal.png',
'campaign-code/theory370/analytic/sources/petz1985-page5-literal.png',
'campaign-code/theory370/analytic/sources/petz1985-page6-literal.png',
'campaign-code/theory370/root/EML-Gamma-finite-expression-and-certified-limit-v1.md',
'campaign-code/theory370/root/EML-Gamma-rational-parameter-certificates-v1.json',
'campaign-code/theory370/root/EML-Gamma-primary-sources/2508.21237v1-primary.html',
'campaign-code/theory370/root/EML-Gamma-question-before-constructor-v1.json',
'campaign-code/theory370/root/EML-Gamma-proposals-v1/freeze-v1.json',
'campaign-code/theory369/analytic/proof-v1.md',
'campaign-code/theory361/root-crossed-carrier-proof.md',
]
packet=dict(schema='Theory370IndependentAnalyticReconstruction-v1',inputs=list(map(pin,inputs)),receipts=receipts,automatic_promotions=0,native_ports=0,formal_proofs=0,script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(OUT/'exact-reconstruction-v1.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',exact_receipt_families=len(receipts),Gamma_schedule_cases=len(case_receipts),prospective_facets=sum(f['proof_component']=='prospective'for f in fac),automatic_promotions=0)))
