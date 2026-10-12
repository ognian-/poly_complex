"""Fresh service boundary and changed-receiver tests, recorded through public direct CLI."""
from pathlib import Path
import json,subprocess,copy,hashlib
P=Path(__file__).resolve().parent; A=P.parent/'analytic';ROOT=P.parents[2]
checks=[]
def call(tag,stem,obj,expected=None,raw=None):
 ip=P/(tag+'-input-v1.json');op=P/(tag+'-output-v1.json')
 ip.write_text(raw if raw is not None else json.dumps(obj)+'\n')
 cmd=['./campaign-code/theory361/run-python.sh',str(A.relative_to(ROOT)/(stem+'_v1.py')),'--input',str(ip.relative_to(ROOT))]
 c=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=300);op.write_text(c.stdout)
 o=json.loads(c.stdout);assert c.returncode in [0,2],c.stderr
 if expected: assert o['status']==expected,(tag,o)
 checks.append(dict(tag=tag,command=cmd,input=str(ip.relative_to(ROOT)),output=str(op.relative_to(ROOT)),returncode=c.returncode,status=o['status'],stderr=c.stderr,automatic_promotions=0))
 return o
# No replay of positive fixtures: changed parameters and failure branches are the target.
e=json.loads((A/'erlang-positive-input-v1.json').read_text()); e['attempts']=1;e['prefixes']=e['prefixes'][:1];e['rates']=['3','3']
o=call('erlang-equal-rate', 'erlang_rejection',e,'accepted');assert sum(map(__import__('fractions').Fraction,o['conditional_simplex_sample']))==1
e0=copy.deepcopy(e);e0['prefixes'][0][0]=0
call('erlang-endpoint-stop','erlang_rejection',e0,'attempt-budget-stop')
en=copy.deepcopy(e);en['prefixes'][0][:-1]=[2**en['bits']-1]*sum(en['shapes'])
call('erlang-normalizer-stop','erlang_rejection',en,'attempt-budget-stop')
eb=copy.deepcopy(e);eb['attempts']=2;eb['prefixes']*=2;eb['prefixes'][1][-1]=True
call('erlang-late-invalid-word','erlang_rejection',eb,'guard-rejected')
call('erlang-duplicate-key','erlang_rejection',None,'guard-rejected',json.dumps(e)[:-1]+',"bits":80}')
# Original angular family changed amplitude and deck weight, distinct from primary q=50 test.
call('angular-changed-amplitude','angular_finite',dict(schema='Theory383FiniteAngular-v1',q='120',amplitude='1/2000'),'certified-strict-witness')
call('angular-nonrational-float','angular_finite',dict(schema='Theory383FiniteAngular-v1',q=120.0,amplitude='1/2000'),'guard-rejected')
# Long-memory regime cannot certify geometric tail at this short truncation.
call('higher-tail-stop','higher_memory',dict(schema='Theory383HigherMemory-v1',shape='1/64',rate='1',time='1/1024',degree=12,terms=1),'partial-tail-unresolved')
call('higher-initial-time','higher_memory',dict(schema='Theory383HigherMemory-v1',shape='1/64',rate='1',time='0',degree=12,terms=1),'checked')
# Density location 3 and negative/zero central ordinates challenge branch conjugacy and normalization.
t=call('thorin-negative-ordinate','thorin_cut',dict(schema='Theory383ThorinCut-v1',density_x='3',ordinates=['-1','0','1'],subdivisions=16,cutoff_bits=12),'checked-original-law')
from fractions import Fraction as F
def interval(z):return [F(x) for x in z]
zero=t['central'][1];assert interval(zero['random_mean_factor_real'])[0]<=1<=interval(zero['random_mean_factor_real'])[1]
assert interval(zero['random_mean_factor_imag'])[0]<=0<=interval(zero['random_mean_factor_imag'])[1]
neg=t['central'][0];pos=t['central'][2]
for name in ['random_mean_factor','mellin']:
 nl,nh=interval(neg[name+'_real']);pl,ph=interval(pos[name+'_real']);assert max(nl,pl)<=min(nh,ph)
 nl,nh=interval(neg[name+'_imag']);pl,ph=interval(pos[name+'_imag']);assert max(nl,-ph)<=min(nh,-pl)
call('thorin-repeated-ordinate','thorin_cut',dict(schema='Theory383ThorinCut-v1',density_x='3',ordinates=['1','1'],subdivisions=16,cutoff_bits=12),'guard-rejected')
i=json.loads((A/'independent-positive-input-v1.json').read_text());i['attempts']=1;i['left_prefixes']=i['left_prefixes'][:1];i['right_prefixes']=i['right_prefixes'][:1]
i['left_prefixes'][0][0]=0;i['right_prefixes'][0][2]=0
z=call('independent-both-fallback','independent_thorin',i,'checked-producer-and-observer');assert z['left_sample']==z['right_sample']=='0';assert z['failed_stops_counted']
ij=copy.deepcopy(i);ij['attempts']=2;ij['left_prefixes']*=2;ij['right_prefixes']*=2;ij['right_prefixes'][1][2]=True
call('independent-late-invalid-word','independent_thorin',ij,'guard-rejected')
ip=copy.deepcopy(i);ip['bits']=64;ip['cut_bits']=28;ip['small_bits']=28
call('independent-insufficient-coupling-bits','independent_thorin',ip,'guard-rejected')
ip=copy.deepcopy(i);ip['source_semantics']='same-stream-reused-for-both-legs'
call('independent-source-correlation','independent_thorin',ip,'guard-rejected')
(P/'service-checks-v1.json').write_text(json.dumps(dict(schema='Theory383AnalyticReviewerServiceChecks-v1',checks=checks,count=len(checks),automatic_promotions=0,native_composable=False),indent=2)+'\n');print(json.dumps(dict(status='PASS',calls=len(checks))))
