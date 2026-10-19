#!/usr/bin/env python3
"""Pure parameterized actual-receiver checks; no writes to frozen evidence."""
from pathlib import Path
import ast,json,hashlib,sys,re
from sage.all import *
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
RB=RealBallField(224);CB=ComplexBallField(224)
def pairs(kv):
 d={}
 for k,v in kv:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def read(p):
 if p.stat().st_size>32768:raise ValueError('request cap')
 return json.loads(p.read_text(),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite JSON')))
def rational(x,lo,hi):
 if type(x)is not str or len(x)>80 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x)is None:raise ValueError('canonical rational string required')
 q=QQ(x)
 if str(q)!=x or not lo<q<=hi:raise ValueError('rational outside strict-lower closed-upper bounds')
 return q
def checkdeps():
 pins=json.loads((D/'analytic-service-inputs-v1.json').read_text())['dependencies']
 for p in pins:
  b=(ROOT/p['path']).read_bytes()
  if len(b)!=p['bytes']or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed dependency '+p['path'])
 return pins
def psi(s):
 z=(CB(QQ(3)/4)*s).sqrt();return (z.log()+RB.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-CB.pi()/2)).real()
def evaluate(req):
 if type(req)is not dict or req.get('schema')!='Theory434PureAnalyticRequest-v1':raise ValueError('exact schema required')
 receiver=req.get('receiver');pins=checkdeps()
 if receiver=='actual324-cable-exact-potential-P1':
  if set(req)!={'schema','receiver','shift','level'}:raise ValueError('exact cable fields')
  s=rational(req['shift'],0,16);level=req['level']
  if type(level)is not int or not 0<=level<=16:raise ValueError('level integer0..16')
  data=json.loads((ROOT/'campaign-code/theory414/analytic/cable-labels-output-v1.json').read_text());ell=list(map(QQ,data['lengths']));assert len(ell)==324 and max(ell)==1
  h=max(ell)/2**level;c2=2+1/(4*s);bound=RB(c2*c2)*(RB(h*h)/RB.pi()**2+RB(s+QQ(1)/4)*RB(h**4)/RB.pi()**4)
  result=dict(shift=str(s),level=level,hmax=str(h),dimension=324*(2**level+1),L2_resolvent_error_bound=str(bound),actual_boundary_form='fullsignedincidenceRobinform withindependentendpointvalues',exact_potential=True,remaining=['weightedCarleman observation/load estimates','time-domain memory rate','originalPF/Work2 stateenergy intertwiner'])
 elif receiver=='actual-Gamma-shape-selected1-to-originalPF81':
  if set(req)!={'schema','receiver','alpha','epsilon'}:raise ValueError('exact observer fields')
  alpha=rational(req['alpha'],1,8);eps=rational(req['epsilon'],0,QQ(1)/4)
  p=ROOT/'campaign-code/theory416/analytic/quantum_haar_v1.py';ns=dict(globals());nodes=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='head'];exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns);pi,_,_,_=ns['head']();K=pi.base_ring();mass=sum(pi[:40]);v=vector(K,[1 if i<40 else -mass/(1-mass)for i in range(81)])
  assert sum(pi)==1 and sum(pi[i]*v[i]for i in range(81))==0
  # Actual Gamma_shape alpha, distinct from clocktime u=2alpha.
  L1=(-2*RB(alpha)*psi(1)).exp();L2=(-2*RB(alpha)*psi(2)).exp();normal=1-L1;moment=(L1-L2)/normal
  lower=min(1-RB(eps)*abs(RB(x))for x in v);assert lower.lower()>0 and moment.lower()>0 and moment.upper()<1
  tangent=[-RB(eps)*RB(pi[i]*v[i])*moment for i in range(81)];fisher=RB(eps*eps)*moment**2*RB(sum(pi[i]*v[i]**2 for i in range(81)));assert fisher.lower()>0
  result=dict(alpha=str(alpha),clock_time=str(2*alpha),selection_shape='1',epsilon=str(eps),Laplace_exponent='2*alpha*psi(s)',normalizer=str(normal),selected_Laplace1=str(moment),reference_weights=list(map(str,pi)),tangent=list(map(str,tangent)),output_Fisher=str(fisher),positive_kernel_lower_bound=str(lower),kernel='pi_i[1+epsilon*v_i(exp(-max(x,0))-selected_Laplace1)]',source_finite_Fisher_guard='alpha+1>2 verified by alpha>1',strict_information_loss='conditional-score variance positive on fullcontinuous support; finite sourceFisher uses actualshapealpha',remaining=['original80coordinate observables','PFdynamics intertwiner','geometricperiod comparison','physicaliidclock'])
 else:raise ValueError('unknown actual receiver')
 checkdeps()
 return dict(schema='Theory434PureAnalyticCheckedOutput-v1',status='PASS',request=req,result=result,dependencies=pins,automatic_promotions=0,native_composable=False,writes_frozen_artifacts=False)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request JSON required')
  print(json.dumps(evaluate(read(Path(sys.argv[1]))),indent=2))
 except(ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:
  print(json.dumps(dict(status='REFUSED',reason=str(e),automatic_promotions=0)));sys.exit(2)
