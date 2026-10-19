from pathlib import Path
import subprocess,json,hashlib
P=Path(__file__).resolve().parent;R=P.parents[2];(P/'runtime').mkdir(exist_ok=True)
rows=[]
for req in sorted((P/'requests').glob('*.json')):
 r=subprocess.run(['python3',str(P/'full36_checker_v1.py'),'--input',str(req)],cwd=R,capture_output=True,text=True)
 (P/'runtime'/(req.stem+'-stdout.json')).write_text(r.stdout)
 (P/'runtime'/(req.stem+'-stderr.json')).write_text(r.stderr)
 positive=req.stem in ['positive','changed-valid','nonintegral-separator']
 assert r.returncode==(0 if positive else 2),(req.stem,r.stderr)
 answer=json.loads(r.stdout if positive else r.stderr)
 assert answer['automatic_promotions']==0 and answer['atlas_mutated']is False
 if positive:
  assert answer['ambient_integral']==(req.stem!='nonintegral-separator')
  assert answer['arithmetic_preserves_integrality']
 if req.stem=='nonintegral-separator':assert answer['nonintegral_dual_witness']=={'dual_cycle_index':0,'period':'1/2'}
 rows.append({'request':req.name,'returncode':r.returncode,'status':answer['status'],'expected':True,'input_sha256':hashlib.sha256(req.read_bytes()).hexdigest()})
(P/'validation-v1.json').write_text(json.dumps({'schema':'Theory438Full36ServiceValidation-v1','status':'PASS','cases':rows,'automatic_promotions':0,'native_calls':0},indent=2)+'\n')
print('PASS',len(rows),'finite requests, including8 hostile refusals')
