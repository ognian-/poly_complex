"""Independent bounded review probes; never writes primary or atlas artifacts."""
from sage.all import *
from pathlib import Path
from fractions import Fraction
from itertools import product
from collections import Counter
import hashlib, importlib.util, json

D=Path(__file__).resolve().parent
A=D.parent/'analytic'
def load_module(name,path):
    sp=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def enc(x): return [str(QQ(x.lower())),str(QQ(x.upper()))]
out={'schema':'Theory416IndependentAnalyticChecks-v1','automatic_promotions':0}

# Verify the sealed evidence, not its truth, before making independent checks.
seal=json.loads((A/'seal-v1.json').read_text())
bad=[]
for p in seal['files']:
    b=Path(p['path']).read_bytes()
    if hashlib.sha256(b).hexdigest()!=p['sha256'] or len(b)!=p['bytes']:bad.append(p['path'])
out['seal']={'files':len(seal['files']),'mismatches':bad};assert not bad

# Reconstruct head rates independently from the two conditional partitions.
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen()
lam=(67+r)/150
ratio=(QQ(4)/15)/(lam-QQ(8)/15)
w=[9*ratio**2 if i<40 else K(10) for i in range(81)]
pi=vector(K,w)/sum(w)
am=[sum(pi[j] for j in range(81) if (j<40)==(i<40)) for i in range(81)]
bm=[sum(pi[j] for j in range(81) if j%3==i%3) for i in range(81)]
C=matrix(K,81,lambda i,j:pi[j]*(int((i<40)==(j<40))/am[i]+QQ(3)/2*int(i%3==j%3)/bm[i]))
diag=diagonal_matrix(C.diagonal());Q=C-diag
Q2=C*C-diag*C-C*diag+diag*diag
assert Q2==Q*Q
assert all(pi[i]*Q[i,j]==pi[j]*Q[j,i] for i in range(81) for j in range(81))
m=min(Q2[i,j]/pi[j] for i in range(81) for j in range(81))
assert m==(-533871*r+5558072403)/1923378880 and m>0
index=sum(1/x for x in pi);assert index==QQ(65978)/9
R=RealBallField(160)
wrong_order=diagonal_matrix(QQ,[1,QQ(1)/2])*matrix(QQ,[[1,1],[1,1]])*diagonal_matrix(QQ,[1,QQ(1)/2])-matrix(QQ,[[1,1],[1,1]])/4
assert wrong_order.det()<0
bell=[]
for d in [3,5]:
    v=vector(QQ,[int(i==j) for i in range(d) for j in range(d)])
    assert (d*identity_matrix(QQ,d*d)-v.column()*v.row())*v==0
    hostile=(d-QQ(1)/d)*identity_matrix(QQ,d*d)-v.column()*v.row()
    bell.append({'dimension':d,'sharp_index':d*d,'lower_index':d*d-1,'negative_quadratic':str(v*hostile*v)})
# A uniform endpoint-t=1 Bell lower bound grows linearly with N.
c0=R(QQ(3)/4).log()/2+R.euler_constant()
endpoint_slope=(-c0).exp()*((-R(QQ(1)/12)).exp()-QQ(1)/4)
assert endpoint_slope.lower()>0
out['quantum']={'two_jump_min':str(m),'head_index':str(index),'non_scalar_survival_hostile_det':str(wrong_order.det()),'new_Bell_dimensions':bell,'t1_Bell_linear_slope_lower':enc(endpoint_slope),'finite_ancilla_uniform_upper_threshold':'t>1'}

# Integrate the cubic correction using beta integrals, not expanded polynomials.
cable=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'))
starts,ends=cable['edge_starts'],cable['edge_ends'];lengths=list(map(QQ,cable['lengths']))
v=[QQ(0)]*81
for j in cable['outgoing_fibers'][0]:v[starts[j]]-=1;v[ends[j]]+=1
norm=sum(l**3*((v[s]**2+v[e]**2)/105-v[s]*v[e]/70) for s,e,l in zip(starts,ends,lengths))
assert norm==QQ(1453903301)/1600967592
bn=[]
for n in [5,13,41,101]:
    aa=QQ(1)/(2*n+1)+QQ(2*n)/((2*n+1)*(2*n+2))+QQ(2*n*n)/((2*n+1)*(2*n+2)*(2*n+3))
    beta=lambda k:QQ(factorial(k)**2)/factorial(2*k+1)
    cross=(1+n)*beta(n)+n*n*beta(n+1)
    sq=2*sum(lengths)*(aa+cross)
    bn.append({'n':n,'input_norm_squared':str(sq),'display':str(R(sq))})
out['cable']={'correction_squared_norm':str(norm),'changed_boundary_layers':bn,'conclusion':'Same rho(E00) is not even closable as an L2 operator: f_n->0 while rho(E00)f_n->nonzero correction. No bounded extension, nor equivalent-L2-metric repair.'}

# Alternative original-B certificate: unshifted Taylor with exact row-norm tail.
B=matrix(QQ,json.load(open('campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json'))['bidomain_matrix'])
assert B==B.T and B*vector(QQ,[1]*81)==0
L=max(sum(abs(x) for x in row) for row in B.rows());Bball=B.change_ring(R)
samples=[]
for t in [QQ(1)/20,QQ(1)/10]:
    term=identity_matrix(R,81);total=term
    for k in range(1,41):term=term*(-t*Bball)/k;total=total+term
    tail=(t*L)**41/factorial(41)/(1-t*L/42)
    lo=min(x.lower() for x in total.list())-R(tail).upper()
    hi=min(x.upper() for x in total.list())+R(tail).upper()
    assert hi<0 if t==QQ(1)/20 else lo>0
    samples.append({'t':str(t),'minimum_enclosure':[str(QQ(lo)),str(QQ(hi))],'display':str(R(lo).union(R(hi))),'tail':str(tail),'degree':40})
out['bidomain']={'exact_row_norm':str(L),'method':'Unshifted Taylor40, infinity-norm geometric remainder; independent of primary shifted spectral Taylor60.','samples':samples,'same_receiver_symmetric_rowsumzero':True}

# Rational z=u/c reconstruction of the actual degree-two map and ramification.
P=PolynomialRing(QQ,'z');z=P.gen();F=P.fraction_field();z=F(z)
U=z/(z+1)**2;elliptic=lambda x:QQ(4)/3*x**3+9*x*x-6*x+1
assert elliptic(U)==(3*z**3+1)*(z**3+3)/(3*(z+1)**6)
assert U(1/z)==U and U-QQ(1)/4==-(z-1)**2/(4*(z+1)**2)
assert U.derivative()==(1-z)/(z+1)**3
res0=1/((QQ(1)/4*(QQ(1)/4-1))**2*elliptic(QQ(1)/4))
assert res0==QQ(1024)/3
out['period']={'rational_coordinate':'z=u/c','actual_curve_and_map_identity':True,'base_branch_residue_squared':str(res0),'pullback_branch_residue_squared':str(4*res0),'cup_reconstruction':'At infinity t=-U/V, U~1/((4/3)t²), omega~2dt, eta~(3/2)t^-2dt. Res((integral omega)eta)=3, in retained positive convention; degree2 pullback yields6.','integral_marked_inverse':False}

# Inspect the final enclosure width; this is exact arithmetic on frozen output.
shape=json.loads((A/'selected-shape-mellin-output-v1.json').read_text())
prec=[]
for row in shape['checks']:
    lo,hi=map(QQ,row['value_interval']);rad=(hi-lo)/2;target=QQ(row['request']['absolute_error'])
    prec.append({'request':row['request'],'exact_radius':str(rad),'radius_display':str(R(rad)),'requested_final_error_met':bool(rad<=target)})
assert not prec[0]['requested_final_error_met']
out['selected_mellin_precision']=prec

# Independent stopped-cylinder examples use a different stop and a 3-bit block.
conditional={}
for bits in product([0,1],repeat=7):
    tau=next((i for i in range(2,5) if bits[i-2:i]==(1,1)),4)
    key=(tau,bits[:tau]);conditional.setdefault(key,Counter())[bits[tau:tau+3]]+=1
assert all(len(c)==8 and len(set(c.values()))==1 for c in conditional.values())
out['freshbits']={'stop':'first adjacent11 after bit2, cap4','fresh_block_length':3,'stopped_histories':len(conditional),'conditional_uniform_verified':True,'law_premise':'iid fair product measure supplied, not inferred from deterministic bits'}

# New recorder cut and an explicit measurement of all validation transitions.
rec=load_module('review_recorder',A/'recorder_resume_v1.py')
original_validate=rec.validate_checkpoint;calls=[]
def counted(c,a,b):calls.append(c['source_steps']);return original_validate(c,a,b)
rec.validate_checkpoint=counted
req={'schema':'Theory416RecorderResumeRequest-v1','left':13,'right':7,'additional_recorder_budget':123,'checkpoint':None}
first=rec.execute(req);first_calls=list(calls);calls.clear()
second=rec.execute(dict(req,additional_recorder_budget=2000000,checkpoint=first['checkpoint']))
assert second['status']=='PASS' and second['value']==91
validation_sum=sum(calls)
assert validation_sum>second['validation_source_steps']
bad=__import__('copy').deepcopy(first['checkpoint']);bad['history'][0][0]='forged-state'
try:rec.execute(dict(req,checkpoint=bad));accepted=True
except ValueError:accepted=False
assert not accepted
out['recorder']={'changed_operands':[13,7],'value':91,'initial_cut_status':first['status'],'initial_checkpoint_source_steps':first['checkpoint']['source_steps'],'initial_actual_validation_steps':sum(first_calls),'resume_validation_pass_lengths':calls[:-1] if len(calls)>2 else calls,'resume_actual_validation_steps_before_hostile':validation_sum,'resume_reported_validation_steps':second['validation_source_steps'],'history_tamper_rejected':True,'qualification':'Output counts pre-continuation validation only; final checkpoint validation is extra work and must also be reported.'}

(D/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent head/cable/B/period/bit/recorder checks; sealed-v1 precision and validation-accounting qualifications confirmed')
