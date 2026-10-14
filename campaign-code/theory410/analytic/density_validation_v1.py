from pathlib import Path
import json,subprocess,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];base=json.load(open(D/'density-positive-input-v1.json'))
variants={'wrong-receiver':dict(base,receiver='selected-incomplete-Gamma'),'bool-order':dict(base,derivative=True),'noncanonical':dict(base,u='8/1'),'unknown':dict(base,forgotten=True),'negative-x':dict(base,x='-1')}
rows=[]
for name,obj in variants.items():
 p=D/f'density-hostile-{name}-input-v1.json';p.write_text(json.dumps(obj,indent=2)+'\n')
 r=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(D/'density_inversion_v1.py'),str(p)],capture_output=True,text=True,cwd=ROOT);out=json.loads(r.stdout);assert r.returncode==2 and out['status']=='REJECT'
 op=D/f'density-hostile-{name}-output-v1.json';op.write_text(r.stdout);rows.append({'case':name,'input':str(p.relative_to(ROOT)),'output':str(op.relative_to(ROOT)),'exit_code':r.returncode,'status':'REJECT'})
p=D/'density-hostile-duplicate-input-v1.json';p.write_text(json.dumps(base)[:-1]+',"u":"10"}\n');r=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(D/'density_inversion_v1.py'),str(p)],capture_output=True,text=True,cwd=ROOT);assert r.returncode==2 and json.loads(r.stdout)['status']=='REJECT';op=D/'density-hostile-duplicate-output-v1.json';op.write_text(r.stdout);rows.append({'case':'duplicate','input':str(p.relative_to(ROOT)),'output':str(op.relative_to(ROOT)),'exit_code':2,'status':'REJECT'})
for n in['positive','changed']:
 assert json.load(open(D/f'density-{n}-output-v1.json'))['status']=='PASS'
 rows.append({'case':n,'input':str((D/f'density-{n}-input-v1.json').relative_to(ROOT)),'output':str((D/f'density-{n}-output-v1.json').relative_to(ROOT)),'status':'PASS'})
(D/'density-validation-output-v1.json').write_text(json.dumps({'schema':'Theory410DensityValidation-v1','rows':rows,'independent_comparison':'campaign-code/theory410/analytic/density-independent-output-v1.json','automatic_promotions':0},indent=2)+'\n');print('PASS density2positivechanged and6strictschemahostiles')
