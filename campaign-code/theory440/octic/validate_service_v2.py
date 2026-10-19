"""Actual changed-target and hostile supplied-request service checks."""
from pathlib import Path
import json,subprocess,hashlib,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
(P/'runtime').mkdir(exist_ok=True);runs=[]
for path in sorted((P/'requests').glob('*.json')):
 start=time.time();r=subprocess.run(['python3',str(P/'plane_cycle_checker_v1.py'),'--input',str(path)],capture_output=True,text=True)
 (P/'runtime'/f'{path.stem}-stdout.json').write_text(r.stdout)
 (P/'runtime'/f'{path.stem}-stderr.json').write_text(r.stderr)
 expected=path.stem in ['positive','changed-valid','zero']
 assert r.returncode==(0 if expected else 2),(path,r.stderr)
 answer=json.loads(r.stdout if expected else r.stderr)
 assert answer['status']==('checked'if expected else 'guard-rejected')
 assert answer['automatic_promotions']==0
 if path.stem=='positive':assert answer['degree']==0 and answer['self_intersection']==336 and answer['primitive']
 if path.stem=='zero':assert answer['degree']==0 and answer['self_intersection']==0
 runs.append({'request':str(path.relative_to(ROOT)),'exit_code':r.returncode,'expected_checked':expected,
              'status':answer['status'],'seconds':time.time()-start,
              'stdout_sha256':hashlib.sha256(r.stdout.encode()).hexdigest(),'stderr_sha256':hashlib.sha256(r.stderr.encode()).hexdigest()})
(P/'service-validation-v2.json').write_text(json.dumps({'schema':'Theory440OcticPlaneServiceValidation-v1','status':'PASS','runs':runs,'automatic_promotions':0,'independent_review':False},indent=2)+'\n')
print('PASS',len(runs),'supplied-input checks')
