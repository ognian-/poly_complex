"""Fresh changed and hostile public invocation controls for three analytic services."""
from pathlib import Path
from fractions import Fraction
import json, subprocess, time
D=Path(__file__).resolve().parent; ROOT=D.parents[2]; rows=[]; start=time.monotonic()
def run(family,tag,req,expect):
 p=D/(family+'-'+tag+'-request.json'); p.write_text(json.dumps(req,indent=2)+'\n')
 script=ROOT/'campaign-code/theory417/runtime'/ (family.replace('-','_')+'_service_v1.py')
 cmd=['bash','campaign-code/theory361/run-python.sh',str(script),'--input',str(p)]
 result=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=180)
 (D/(family+'-'+tag+'-output.json')).write_text(result.stdout)
 assert result.stderr=='',result.stderr
 data=json.loads(result.stdout); assert data['status']==expect,(family,tag,data)
 assert data['automatic_promotions']==0 and result.returncode==(0 if expect=='PASS' else 2)
 rows.append({'family':family,'tag':tag,'status':expect,'request':str(p.relative_to(ROOT)),'output':str((D/(family+'-'+tag+'-output.json')).relative_to(ROOT))})
 return data
for b in [1,2,3]:
 req={'schema':'Theory417OffsetMellinRequest-v1','receiver':'original-k1-r2-Gamma-selected-law','u':str(2*b+3),'shape':'1','offset':b,'absolute_error':'1/1000'}
 data=run('selected-offset-mellin','changed-b'+str(b),req,'PASS')
 lo,hi=map(Fraction,data['value_interval']); assert 0<lo<hi and hi-lo<Fraction(1,500)
 run('selected-offset-mellin','boundary-b'+str(b),dict(req,u=str(2*b)),'GUARD_REJECTED')
run('selected-offset-mellin','noninteger',dict(req,offset='3/2'),'GUARD_REJECTED')
req={'schema':'Theory417NormalAncillaryEntropyRequest-v1','receiver':'actual81-matrix-unit-head-UHF-Gamma-DX-coupling','window':'3/5','time':'19/7','ancilla_kind':'arbitrary-von-Neumann-spatial','state_kind':'normal-finite-Araki-relative-entropy'}
data=run('normal-ancillary-entropy','changed',req,'PASS'); assert data['completed_windows']==4
run('normal-ancillary-entropy','singular',dict(req,state_kind='singular'),'GUARD_REJECTED')
run('normal-ancillary-entropy','wrong-clock',dict(req,receiver='original-killed-L81-clock'),'GUARD_REJECTED')
req=json.load(open(ROOT/'campaign-code/theory417/analytic/gem-prefix-positive-request-v1.json'))
req.update(u='7/2',selection_shape='5/4')
data=run('gamma-gem-prefix','changed',req,'PASS'); assert data['alpha']=='7/4'
refined=dict(req,prefixes={k:v+'01101001' for k,v in req['prefixes'].items()})
fine=run('gamma-gem-prefix','refinement',refined,'PASS')
lo,hi=map(Fraction,data['finite_Zn_interval']); fl,fh=map(Fraction,fine['finite_Zn_interval']); assert lo<=fl<=fh<=hi
run('gamma-gem-prefix','false-law',dict(req,receiver='deterministic-prefix-proves-iid'),'GUARD_REJECTED')
run('gamma-gem-prefix','boundary',dict(req,prefixes=dict(req['prefixes'],G='0'*24)),'GUARD_REJECTED')
(D/'service-controls-receipt-v1.json').write_text(json.dumps({'status':'PASS','rows':rows,'nested_prefix_verified':True,'runtime_seconds':time.monotonic()-start,'automatic_promotions':0,'authority':'fresh public callable changed/hostile checks; no promotion'},indent=2)+'\n')
print('PASS',len(rows),'public service controls')
