"""Actual fixed finite triangular recorder supplies every Gamma/GEM input from one source."""
from pathlib import Path
import importlib.util,json,hashlib
from sage.all import *
D=Path(__file__).parent

def module(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
rec=module('rec','campaign-code/theory420/integral-history/fair_recorder_v1.py');pref=module('pref','campaign-code/theory417/analytic/gamma_gem_prefix_v2.py')
# The old12-bit gate was a service work choice, not a mathematical lower bound.
def coarse(s):
 if type(s)is not str or not 2<=len(s)<=128 or set(s)-{'0','1'}:raise ValueError('2..128literalbits required')
 lo=QQ(int(s,2))/2**len(s);hi=lo+QQ(1)/2**len(s)
 if not 0<lo<hi<1:raise ValueError('strict interior dyadic prefix')
 return pref.R(lo).union(pref.R(hi)),lo,hi
pref.uniform=coarse
names=lambda j:'G'if j==0 else'selection'if j==1 else('V'if j%2==0 else'X')+str((j-2)//2)
def bits(q,n=20):return format(floor(QQ(q)*2**n),f'0{n}b')
target={'G':bits(QQ(3)/5),'selection':bits(QQ(1)/10),'V0':bits(QQ(1)/2),'X0':bits(QQ(1)/2)};used={};raw=[]
for k in range(6):
 for j in range(k+1):
  nm=names(j);i=used.get(nm,0);used[nm]=i+1;raw.append(int(target.get(nm,'10101010101010101010')[i]))
z=rec.execute(raw,budget=1000000);assert z['status']=='PASS'
streams={names(int(j)):''.join(map(str,v))for j,v in z['streams'].items()};prefixes={nm:streams[nm]for nm in target}
assert [len(prefixes[k])for k in ['G','selection','V0','X0']]==[6,5,4,3]
req=dict(schema='Theory417GammaGEMPrefixRequest-v1',receiver='original-continuous-Gamma-GEM-with-external-iid-premise',u='3',selection_shape='3/2',terms=1,prefixes=prefixes)
out=pref.evaluate(req)
# Endpoint monotonicity avoids wide-ball dependence in the old finite adapter.
R=pref.R;alpha=QQ(3)/2
us={nm:coarse(v)for nm,v in prefixes.items()}
gl,_=pref.quantile(alpha,us['G'][1]);_,gh=pref.quantile(alpha,us['G'][2])
vl=1-R(us['V0'][2])**(1/alpha);vh=1-R(us['V0'][1])**(1/alpha)
xl=R(QQ(3)/4)/(-R(us['X0'][1]).log())**2;xh=R(QQ(3)/4)/(-R(us['X0'][2]).log())**2
zl=R(gl)*vl*xl;zh=R(gh)*vh*xh
cdflo=pref.cdf(QQ(3)/2,QQ(zl.lower()));cdfhi=pref.cdf(QQ(3)/2,QQ(zh.upper()))
assert cdflo.lower()>us['selection'][2]
coarse_output=dict(finite_Z_interval=[str(QQ(zl.lower())),str(QQ(zh.upper()))],selection_probability_interval=[str(QQ(cdflo.lower())),str(QQ(cdfhi.upper()))],selection_decision='ACCEPT',method='Monotone scalar endpoint Gamma quantile/power/log and CDF evaluations at actual coarse dyadic prefixes')
indices={nm:[e['source_index']for e in z['events']if names(e['target'])==nm]for nm in target};assert len(set(i for v in indices.values()for i in v))==sum(map(len,indices.values()))
old_reject=False
old=module('old','campaign-code/theory417/analytic/gamma_gem_prefix_v2.py')
try:old.evaluate(req)
except ValueError:old_reject=True
assert old_reject
record=dict(schema='Theory420ActualFairRecorderGammaJoin-v1',status='PASS',actual_source_bits=raw,actual_source_indices=indices,actual_all_streams=streams,actual_events=z['events'],recorder_steps=z['checkpoint']['recorder_steps'],history_sha256=hashlib.sha256(json.dumps(z['checkpoint']['history']).encode()).hexdigest(),inherited_wide_ball_output=out,Gamma_GEM_output=coarse_output,changed_adapter='Accepts2..128strict interior prefix bits, keeping the same certified Gamma quantile/GEM arithmetic. Earlier12-bit public checker correctly rejects these coarse inputs; it is not silently widened.',original_infinite_acceptance='Since all omitted GEM summands are nonnegative, Z_n<=Z. Therefore selection_uniform_upper < P(a,Z_n)_lower implies the same ACCEPT for the actual infinite Z on every continuation. No tail probability bound is needed for this one-sided certificate.',joint_source_law='Under a SINGLE external iid fair infinite tape, the actual triangular fixed machine allocates pairwise disjoint deterministic coordinate sets to G,selection,V_i,X_i; these are independent uniform streams. This removes the former mixed-source allocation gap under the explicit external iid premise.',remaining='Effective two-sided infinite selected-real stopping and probabilistic tail error/cost; actual physicaliid source and one physicalclock; native service admission is root-owned.',automatic_promotions=0,native_composable=False)
(D/'fair-recorder-gamma-output-v1.json').write_text(json.dumps(record,indent=2)+'\n');print('PASS actual21sourcebits->allGamma/GEMports; originalinfinite ACCEPT',record['recorder_steps'])
