"""Actual CLI tests of the newly admitted component in its prepublication configuration."""
from pathlib import Path
import subprocess,json,gzip,os,copy
from hashlib import sha256
R=Path(__file__).resolve().parents[3];D='campaign-code/theory389/root/native-probes/';B=R/D
cfg=D+'configuration-v1.json';base=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',cfg]
def run(name,args,input=None,expected=0):
 p=subprocess.run(base+args,cwd=R,input=input,text=True,capture_output=True,timeout=120,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
 payload={'argv':base+args,'returncode':p.returncode,'stdout':json.loads(p.stdout) if p.stdout else None,'stderr':p.stderr}
 with gzip.open(B/(name+'-public-v1.json.gz'),'wt') as f:json.dump(payload,f,sort_keys=True)
 assert p.returncode==expected,(name,p.returncode,p.stderr[:2000]);return payload['stdout']
rows=[]
for name,budget in [('positive',3),('changed',3),('partial',2),('shape-zero',3),('tiny-shape',3),('cost-short',3)]:
 args=['native','--given',D+name+'-given-v1.json','--request',D+name+'-request-v1.json','--goal',D+name+'-goal-v1.json','--execute','--reviewer','Theory389-root','--evidence','review-analytic-scale/seal-v1.json','--checker-budget',str(budget),'--max-steps','3']
 d=run(name,args);res=d['result']['result'];rows.append({'name':name,'status':res['status'],'calls':res['checker_calls'],'final':res['result'] is not None})
 assert res['status']==('constructed' if name in ['positive','changed'] else 'budget-stop' if name=='partial' else 'no-certificate')
run('stdin-request',['native','--given',D+'positive-given-v1.json','--request','-','--max-steps','3'],input=(B/'positive-request-v1.json').read_text())
r=run('interfaces',['interfaces','--given',D+'positive-given-v1.json','--output-sort','DirichletInterval388']);assert len(r['result']['interfaces'])==1
for sort in ['BetaInterval388','SharedEulerFactors388','DirichletInterval388']:
 p=B/(sort+'-forged-v1.json');p.write_text(json.dumps([{'id':'source','type':sort,'value':{}}]))
 run(sort+'-forged',['native','--given',str(p.relative_to(R)),'--request',D+'positive-request-v1.json'],expected=2)
p=B/'mismatched-goal-v1.json';g=json.loads((B/'positive-goal-v1.json').read_text());g['label']='changed-unreviewed-goal';p.write_text(json.dumps(g))
run('goal-mismatch',['native','--given',D+'positive-given-v1.json','--request',D+'positive-request-v1.json','--goal',str(p.relative_to(R)),'--execute','--reviewer','root','--evidence','review','--checker-budget','3'],expected=2)
summary={'schema':'Theory389PublicNativeRouteValidation-v1','status':'PASS','cases':rows,'raw_forgery_types_rejected':3,'mismatched_goal_rejected':True,'stdin_request_and_interface_discovery':True,'current_aliases_changed':False,'configuration':cfg,'automatic_promotions':0}
(B/'public-validation-v1.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary))
