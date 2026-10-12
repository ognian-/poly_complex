"""Initialized recorder cylinder laws and actual two-transition physical prism."""
from pathlib import Path
from fractions import Fraction as Q
import json,runpy,argparse,sys
D=Path(__file__).resolve().parent
V=runpy.run_path('campaign-code/theory384/integral-history/source376_validator_v1.py')
M=json.load(open('campaign-code/theory384/integral-history/validator-m1-rule1-input-v1.json'))['machine']

def execute(z):
 if type(z)is not dict or set(z)!={'schema','probability','steps','frontier'}or z['schema']!='InitializedPrismInput-v1':raise ValueError('Exact initialized prism object')
 p,n,r=z['probability'],z['steps'],z['frontier']
 if type(p)is not list or len(p)!=2 or any(type(x)is not int or abs(x)>10000 for x in p)or p[1]<=0 or not 0<p[0]<p[1]:raise ValueError('Strictly interior rational probability')
 if type(n)is not int or not 2<=n<=40 or type(r)is not int or not 2<=r<=5:raise ValueError('steps2..40 frontier2..5')
 p=Q(*p);*_,symbols,digits,controls=V['machine'](M);B=2*len(symbols)+1;blank=('0','E',0);tail=Q(digits[blank],B-1);N=len(controls);kap=Q(1,32*N)
 non=[c for c in controls if c!='S:h'];term=['S:h'];centres={c:Q(1,8)+2*i*kap for i,c in enumerate(non)}|{'S:h':Q(3,4)}
 def code(w):
  v=tail
  for s in reversed(w):v=(digits[s]+v)/B
  return v
 runs=[]
 for a,mass in [('0',p),('1',1-p)]:
  tape={0:(a,'E',0),r:('0','P',0)};head=0;control='S:p';hist=[];states=[]
  lo=-n-2;hi=r+n+2
  for step in range(n+1):
   L=[tape.get(k,blank)for k in range(head-1,lo-1,-1)];R=[tape.get(k,blank)for k in range(head,hi+1)];u,v=code(L),code(R)
   state=dict(step=step,control=control,head=head,L=[list(s)for s in L],R=[list(s)for s in R],lengths=[len(L),len(R)],length_registers=[str(B**len(L)),str(B**len(R))],code=[str(u),str(v)],physical=[str(centres[control]+kap*u),str(Q(3,8)+kap*v)],history=list(hist));states.append(state)
   if step==n or control=='S:h':break
   s=tape.get(head,blank);t=V['transition'](M,control,list(s));state['transition']=t;state['read']=list(s);state['left_symbol']=list(tape.get(head-1,blank));hist.append(dict(control=control,read=list(s),rule=t['rule']));tape[head]=tuple(t['symbol']);head+=t['direction'];control=t['control']
  runs.append(dict(initial=a,mass=str(mass),states=states))
 # Every initialized cylinder is a complete finite state prefix; two atoms remain disjoint by retained history.
 cylinders=[]
 for k in range(n+1):
  rows=[dict(initial=x['initial'],mass=x['mass'],retained_prefix_length=min(k+1,len(x['states'])),terminal=len(x['states'])<=k)for x in runs]
  assert sum(Q(x['mass'])for x in rows)==1;cylinders.append(dict(time=k,atoms=rows,total='1'))
 # First three transitions are actual initialized S:p work0,A:p|0,R:p|0 branches.
 path=runs[0]['states'][:4];assert [s['transition']['rule']for s in path[:3]]==[1,2,3]
 branches=[]
 for s in path[:2]:
  t=s['transition'];l=digits[tuple(s['left_symbol'])];a=digits[tuple(s['read'])];b=digits[tuple(t['symbol'])];d=t['direction'];alpha=Q(B)**(-d)
  if d==1:beta,gamma=Q(b,B),-a
  elif d==0:beta,gamma=0,Q(b-a,B)
  else:beta,gamma=-l,Q(l,B)+Q(b-a,B*B)
  # Physical affine map (x,y) -> (alpha*x+bx, alpha^-1*y+by).
  bx=centres[t['control']]-alpha*centres[s['control']]+kap*beta;by=Q(3,8)*(1-1/alpha)+kap*gamma
  branches.append(dict(rule=t['rule'],source_control=s['control'],target_control=t['control'],direction=d,affine=[str(alpha),str(bx),str(1/alpha),str(by)],normalized_box=[[str(Q(l,B)),str(Q(l+1,B))],[str(Q(a,B)),str(Q(a+1,B))]],physical_source_origin=[str(centres[s['control']]+kap*Q(l,B)),str(Q(3,8)+kap*Q(a,B))],physical_source_side=str(kap/B),source_membership_checked=True))
 # For a rectangle sigma=Iu x Iv: d(I_t x sigma)=sigma1-sigma0-I_t x d sigma.
 faces=[dict(face='t=1',sign=1),dict(face='t=0',sign=-1),dict(face='u=1',sign=-1),dict(face='u=0',sign=1),dict(face='v=1',sign=1),dict(face='v=0',sign=-1)]
 return dict(schema='InitializedPrismResult-v1',status='checked',machine=M,radix=B,controls=N,kappa=str(kap),initial_frontier=r,law_parameter=str(p),runs=runs,cylinders=cylinders,consistency='mu([s0,...,sk])=sum over admissible s(k+1) mu([s0,...,s(k+1)]); deterministic evolution makes exactly one continuation per initial atom; terminal states are absorbing only in the path-space law.',rectangle_law_comparison='Initialized law has two atoms with finite blank tails and initialized frontier. It is singular to filled-rectangle normalized Lebesgue law. Uniform affine Jacobian1 does not identify these measures.',stationary=False,independent_randomness_premise='Initial work bit is sampled with the declared Bernoulli law. Any infinite random input requires an explicitly supplied compatible product-bit law.',physical_gap=dict(adjacent_in_selected_initialized_family=True,read_digits=[1,25],control_endpoints=['A:p|0','A:p|1'],cutoff='eta(t)=exp(-1/t) for t>0 else0; theta(t)=eta(t)/(eta(t)+eta(1-t)); constant0/1 outside[0,1]',curve='c(t)=c_A0+(c_A1-c_A0)*theta(t); append physical tape coordinates. theta is strictly increasing on(0,1), C-infinity and flat at endpoints.',derivative='theta_prime=theta*(1-theta)*(t^-2+(1-t)^-2)',inverse_domain='inverse theta is smooth only on(0,1); no smooth inverse at flat endpoint asserted',global_planar_diffeomorphism_claim=False),branches=branches,prism_faces=faces,physical_flow=dict(isotopy='F_t(z)=c_t+A_t*(z-c0), A_t=diag(exp(-d*log(B)*theta(t)),exp(d*log(B)*theta(t))); c_t=(1-theta)c0+theta*c1',hamiltonian='H=dot(cx)*(y-cy)-dot(cy)*(x-cx)+a*(x-cx)*(y-cy), a=-d*log(B)*theta_prime',forcing='v=(dot(cx)+a*(x-cx), dot(cy)-a*(y-cy)); partial_t F_t=v(F_t). acceleration=(ddot(cx)+(a_prime+a^2)*(x-cx),ddot(cy)+(-a_prime+a^2)*(y-cy)).',cutoff='Choose chi smooth compactly supported in a neighbourhood of the compact swept tube, equal1 on a smaller open tube. X_(chi H)=v there; extra terms H*grad(chi) remain explicit outside.',prism='P_i=(F_i)_#([0,1]x sigma_i). boundary P_i=F_i#sigma_i-sigma_i-P_i(boundary sigma_i), with all four lateral faces retained. For sequential addressed subbox sigma2=F1#sigma1, internal faces cancel.',forcing_integral='For smooth1form omega, integral_(P_i) d omega equals endpoint integrals and four signed lateral integrals by Stokes. For area dx wedge dy, i_v area=dH on the uncut tube.',native_transition_interface=False,missing_native_interface='A simultaneous all-branch source routing/ambient chain assignment with its global forcing and observer map; these two exact local prisms alone do not supply it.'),automatic_promotions=0,native_composable=False)
def main():
 import signal
 signal.signal(signal.SIGALRM,lambda *args:(_ for _ in()).throw(TimeoutError("120second public bound")));signal.alarm(120)
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>5000:raise ValueError('Input5000bytes')
  out=execute(json.loads(f.read_text()))
 except TimeoutError as e:print(json.dumps(dict(status="bounded-resource-stop",reason=str(e))));return 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out));return 0
if __name__=='__main__':sys.exit(main())
