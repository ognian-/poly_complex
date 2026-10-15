"""Receiver-local finite prefix handoff; only ACCEPT extends monotonically to Z infinity."""
from sage.all import QQ,RealBallField
from pathlib import Path
import importlib.util,json,sys
ROOT=Path(__file__).resolve().parents[3]
sp=importlib.util.spec_from_file_location('gamma_prefix_kernel',ROOT/'campaign-code/theory417/analytic/gamma_gem_prefix_v2.py');pref=importlib.util.module_from_spec(sp);sp.loader.exec_module(pref)
R=RealBallField(200)
def need(c,m):
 if not c:raise ValueError(m)
def evaluate(req):
 need(type(req)is dict and set(req)=={'schema','receiver','bits','events','iid_premise'},'handoff schema fields')
 need(req['schema']=='Theory420RecorderGammaHandoffRequest-v1'and req['receiver']=='original-Gamma-GEM-one-term-with-external-iid-premise','original finite Gamma/GEM receiver')
 need(req['iid_premise']=='external-single-infinite-fair-tape','iid premise must remain external')
 bits=req['bits'];events=req['events'];need(type(bits)is list and len(bits)==21 and all(type(x)is int and x in[0,1]for x in bits),'bounded21literalbits')
 need(type(events)is list and len(events)==len(bits),'complete finite allocation witness')
 targets=[j for k in range(1,7)for j in range(k)];streams={j:[]for j in range(6)};indices={j:[]for j in range(6)};previous=-1
 for i,(event,target)in enumerate(zip(events,targets)):
  need(type(event)is dict and set(event)=={'source_index','target','bit','source_step','marked_pointer'}and all(type(v)is int for v in event.values()),'exact event integer fields')
  need(event['source_index']==i and event['target']==target and event['bit']==bits[i]and event['marked_pointer']==-target-1 and event['source_step']>previous,'retained actual source-coordinate allocation')
  previous=event['source_step'];streams[target].append(bits[i]);indices[target].append(i)
 us={}
 for j in range(4):
  text=''.join(map(str,streams[j]));lo=QQ(int(text,2))/2**len(text);hi=lo+QQ(1)/2**len(text)
  need(2<=len(text)<=128 and 0<lo<hi<1,'strict interior coarse dyadic prefix');us[j]=(lo,hi)
 alpha=QQ(3)/2;gl,_=pref.quantile(alpha,us[0][0]);_,gh=pref.quantile(alpha,us[0][1])
 vl=1-R(us[2][1])**(1/alpha);vh=1-R(us[2][0])**(1/alpha)
 xl=R(QQ(3)/4)/(-R(us[3][0]).log())**2;xh=R(QQ(3)/4)/(-R(us[3][1]).log())**2
 zl=R(gl)*vl*xl;zh=R(gh)*vh*xh;pl=pref.cdf(alpha,QQ(zl.lower()));ph=pref.cdf(alpha,QQ(zh.upper()))
 decision='ACCEPT'if pl.lower()>us[1][1]else'NEEDS_MORE_BITS_OR_TAIL'
 return dict(schema='Theory420RecorderGammaHandoffOutput-v1',status='PASS',receiver=req['receiver'],prefixes={nm:''.join(map(str,streams[j]))for j,nm in enumerate(['G','selection','V0','X0'])},source_indices={nm:indices[j]for j,nm in enumerate(['G','selection','V0','X0'])},finite_Z_interval=[str(QQ(zl.lower())),str(QQ(zh.upper()))],probability_interval=[str(QQ(pl.lower())),str(QQ(ph.upper()))],infinite_selection_decision=decision,law_guard='Conditional on external infinite iid tape; finite data proves enclosure only.',monotonicity_guard='All omitted GEM terms nonnegative. Only lower selection CDF certification extends to infinite Z; finite rejection does not.',residual='No exact infinite selected real, tail-error/cost stopping theorem, physical iid source/clock, native AST or original marked class.',native_composable=False,automatic_promotions=0)
if __name__=='__main__':
 try:print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),sort_keys=True))
 except(ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='GUARD_REJECTED',reason=str(e),automatic_promotions=0,native_composable=False)));sys.exit(2)
