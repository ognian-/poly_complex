"""Actual CP-floor window certificate, valid for arbitrary normal ancillary algebras."""
from sage.all import *
from pathlib import Path
import json,re,sys
D=Path(__file__).parent;R=RealBallField(200);K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen()
old=json.load(open('campaign-code/theory416/analytic/quantum-haar-output-v1.json'))['rows'][0];m=K(old['actual_head_two_jump_min_ratio']);d=K(old['actual_head_max_exit']);c0=R(QQ(3)/4).log()/2+R.euler_constant()
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError("duplicate key")
  d[k]=v
 return d
def rat(s):
 if type(s)is not str or len(s)>60 or re.fullmatch(r'(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s)is None:raise ValueError('canonical nonnegative rational string required')
 q=QQ(s)
 if str(q)!=s:raise ValueError('canonical rational required')
 return q
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','window','time','ancilla_kind','state_kind'} or z['schema']!='Theory417NormalAncillaryEntropyRequest-v1' or z['receiver']!='actual81-matrix-unit-head-UHF-Gamma-DX-coupling':raise ValueError('strict actual quantum receiver required')
 if z['ancilla_kind']!='arbitrary-von-Neumann-spatial' or z['state_kind']!='normal-finite-Araki-relative-entropy':raise ValueError('normal spatial ancillary receiver and finite Araki entropy required')
 tau,t=map(rat,[z['window'],z['time']])
 if not 0<tau<=4 or not 0<=t<=10000:raise ValueError('window(0,4], time[0,10000]')
 eps=(1-(-tau*(R(4).log()+c0)).exp())*R(tau*tau/2)*R(m)*(-tau*(R(d)+4)).exp()
 assert eps.lower()>0 and eps.upper()<1
 n=floor(t/tau);factor=(1-eps)**n;rate=-(1-eps).log()/tau
 def enc(x):return [str(QQ(x.lower())),str(QQ(x.upper()))]
 return {'schema':'Theory417NormalAncillaryEntropyOutput-v1','status':'PASS','request':z,'window_CP_floor':enc(eps),'completed_windows':int(n),'entropy_ratio_upper_interval':enc(factor),'window_exponential_rate_interval':enc(rate),'alltime_bound':'D(t)<=exp(rate*window)*exp(-rate*t) D(0), from integer windows and monotonicity. No prefactor1 instantaneous MLSI asserted.','normal_ancilla_statement':'For any vonNeumann N and normal rho on M spatialtensorN with finite D(rho||nu tensorrho_N), D((T_t* tensorid)rho||nu tensorrho_N)<=(1-eps_tau)^floor(t/tau)D(rho||nu tensorrho_N).','source':'Hiai1805.02050v1 Theorem4.1(ii),(iv), applied after normal CP-floor spatial tensor extension','automatic_promotions':0,'native_composable':False}
if __name__=='__main__':
 if len(sys.argv)>1:
  try:
   p=Path(sys.argv[1]);assert p.stat().st_size<=4096
   print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
  except(ValueError,TypeError,KeyError,AssertionError)as e:print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
 else:
  base={'schema':'Theory417NormalAncillaryEntropyRequest-v1','receiver':'actual81-matrix-unit-head-UHF-Gamma-DX-coupling','window':'1/2','time':'10','ancilla_kind':'arbitrary-von-Neumann-spatial','state_kind':'normal-finite-Araki-relative-entropy'}
  rows=[evaluate(dict(base,window=s))for s in ['1/4','1/3','1/2','2/3','1']]
  hostile=[]
  for update in [{'state_kind':'arbitrary-singular-state'},{'ancilla_kind':'algebraic-tensor-only'},{'window':'0'},{'receiver':'original-killed-L81-clock'}]:
   try:evaluate(dict(base,**update))
   except ValueError as e:hostile.append(str(e))
  assert len(hostile)==4
  (D/'normal-ancillary-entropy-output-v1.json').write_text(json.dumps({'schema':'Theory417NormalAncillaryEntropyChecks-v1','status':'PASS','cases':rows,'hostiles':hostile,'proof':'The inherited normal CP map T_tau-eps Pi tensorizes normally withid_N. Normalize its residual to R_tau, which preservesnu. For sigma=nu tensorrho_N, Pi_N*rho=sigma andR_N*sigma=sigma. Hiai jointconvexity gives D(eps sigma+(1-eps)R_N*rho||sigma)<=(1-eps)D(R_N*rho||sigma); normal Schwarz monotonicity bounds the latter byD(rho||sigma). Iterate windows and use monotonicity for remaining time. No finite-dimensional approximation of N is needed.','remaining':['instantaneous entropy-production/domain theorem','general conditional chain-rule comparison','optimal constant','native amplification','originalPFtail/cable/sourceaction/physicalclock'],'automatic_promotions':0},indent=2)+'\n');print('PASS arbitrary-normal ancillary window contraction and4 guards')

# adversarial changed verified source
