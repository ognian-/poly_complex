"""New AF coherence control and independent spectral NPT quotient evaluation."""
from sage.all import *
from pathlib import Path
import json,sys,time
D=Path(__file__).resolve().parent; R=RealBallField(192); start=time.monotonic()
sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()))
from phase_prefix_inclusions_v1 import stage
prefixes,groups=stage(3)
def aa_weight(x):
 a=AA(2)**(QQ(1)/3); b=AA(3)**(QQ(1)/3)
 return sum(sum(AA(c)*a**j for j,c in enumerate(co.list()))*b**i for i,co in enumerate(x.list()))
old=json.load(open('campaign-code/theory415/analytic/af-all-phases-output-v1.json'))
retained=set(i for row in old['rows'] for i in row['prefix_indices'])
af=[]
for row in old['rows']:
 i=row['prefix_indices'][2]; end=next(e for e,ids in groups.items() if i in ids)
 j=next(j for j in groups[end] if j not in retained and prefixes[j]['grade']==prefixes[i]['grade'])
 wi,wj=aa_weight(prefixes[i]['weight']),aa_weight(prefixes[j]['weight'])
 # A changed actual coherence strength, not the original one-half witness.
 h=(wi*wj).sqrt()/3
 disc=((wi-wj)**2+4*h*h).sqrt(); ev=[(wi+wj+disc)/2,(wi+wj-disc)/2]
 assert min(ev)>0
 loss=sum(R(x)*R(x).log() for x in ev)-R(wi)*R(wi).log()-R(wj)*R(wj).log()
 assert loss.lower()>0
 af.append({'phase':row['phase'],'i':i,'j':j,'amplitude':'sqrt(wi*wj)/3','loss':str(loss),'determinant_ratio':'8/9'})
# Inherited explicit receiver initialization is consumed, not credited as fresh reconstruction.
src=Path('campaign-code/theory415/analytic/npt_full_gradient_v1.py').read_text()
ns={'__file__':str(D/'independent_quantum_v1.py')};exec(src[:src.index('E,P=evaluate(state)')],ns)
state=ns['state']; blocks=ns['blocks']; q=QQ(2)/5; lam=QQ(17)/10
def matrices(d):return [[matrix(AA,[[QQ(x) for x in row] for row in A]) for A in rr] for rr in d]
dirs=matrices(json.load(open('campaign-code/theory415/analytic/npt-full-gradient-output-v1.json'))['rational_direction'])
state=[[A+QQ(1)/10**7*H for A,H in zip(rr,hh)] for rr,hh in zip(state,dirs)]
mass=sum(A.trace() for rr in state for A in rr); assert mass==QQ(7200061)/7200000
print('INHERITED NONUNIT TRACE',mass,flush=True)
def logarithm(A):
 if A.nrows()==1:return matrix(R,[[R(A[0,0]).log()]])
 tr=A.trace(); disc=((A[0,0]-A[1,1])**2+4*A[0,1]**2).sqrt(); e1=(tr+disc)/2;e2=(tr-disc)/2
 assert e1>e2>0
 # Independent divided-difference formula for log of the exact 2x2 block.
 slope=(R(e1).log()-R(e2).log())/R(e1-e2)
 return R(e2).log()*identity_matrix(R,2)+slope*(A.change_ring(R)-R(e2)*identity_matrix(R,2))
def quotient(st):
 E=P=R(0)
 for r,rr in enumerate(st):
  pr=q if r==0 else 1-q
  for k,A in enumerate(rr):
   assert A.det()>0 and A.trace()>0
   B=A.change_ring(R); logs=logarithm(A)+R(27/pr).log()*identity_matrix(R,A.nrows())
   L=R(lam)*(B-diagonal_matrix(B.diagonal()))+B-R(pr)*(st[0][k]+st[1][k]).change_ring(R)
   E+=(B*logs).trace();P+=(L*logs).trace()
 assert E.lower()>0
 return P/E
raw_before=quotient(state); before=quotient([[A/mass for A in rr] for rr in state]); normalized_initial=before; checks=[]
packet=json.load(open('campaign-code/theory417/analytic/npt-successor-gradient-output-v1.json'))
for step in packet['steps']:
 directions=matrices(step['rational_direction'])
 assert sum(H.trace() for rr in directions for H in rr)==0
 state=[[A+QQ(step['step'])*H for A,H in zip(rr,hh)] for rr,hh in zip(state,directions)]
 assert sum(A.trace() for rr in state for A in rr)==mass
 raw_after=quotient(state); assert raw_after.overlaps(R(RealIntervalField(256)(step['quotient'])))
 after=quotient([[A/mass for A in rr] for rr in state]); assert (before-after).lower()>0
 determinants=[]
 for r in range(2):
  C=matrix(AA,3)
  for i in range(3):
   ix=10*i; k=next(k for k,(ids,_) in enumerate(blocks[r]) if ix in ids); pos=blocks[r][k][0].index(ix);C[i,i]=state[r][k][pos,pos]
  for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=state[r][k][0,1]
  determinants.append(C.det())
 assert any(d<0 for d in determinants)
 checks.append({'iteration':step['iteration'],'quotient':str(after),'gain':str(before-after),'negative_partial_transpose':True,'raw_mass':str(mass),'normalized_trace_one_exact':True,'raw_quotient':str(raw_after)});before=after
out={'status':'PASS_WITH_NPT_CORRECTION_REQUIRED','inherited_raw_mass':str(mass),'raw_initial_quotient':str(raw_before),'normalized_initial_quotient':str(normalized_initial),'normalization':'Divide every actual matrix and recorded direction by7200061/7200000; use the same fixed generator/reference. Raw reported417quotients are not normalized state quotients.','reconstruction_inputs':['campaign-code/theory415/analytic/npt_full_gradient_v1.py initialization before E,P=evaluate(state)','campaign-code/theory415/analytic/npt-full-gradient-output-v1.json rational_direction at step1/10000000','campaign-code/theory417/analytic/npt-successor-gradient-output-v1.json rational_direction and step of allthree successive updates'],'AF_changed_controls':af,'NPT_independent_quotient_checks':checks,'gradient_authority':'Only normalized fixed-direction strict descent is validated here. The inherited raw-objective gradients need not equal normalized-objective gradients. Recomputed normalized gradient/optimality remains successor debt.','automatic_promotions':0,'runtime_seconds':time.monotonic()-start}
(D/'independent-quantum-receipt-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS nine changed AF states and three normalized NPT descents; original normalization defect confirmed')
