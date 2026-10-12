"""Public literal contracts reexecuted through the declared Sage launcher."""
from pathlib import Path
from hashlib import sha256
import json, subprocess, os
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).parent
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
registry=ROOT/'campaign-code/theory392/root/proposed-service-registry-v1.json'
doc=json.loads(registry.read_text());services=[r for r in doc['services'] if r['id'] in ['t392-periodic-cube-scale-gluing','t392-retained-cylinder-jones-tower']]
assert len(services)==2
for r in services:
    assert not r['native_composable'] and not r['native_source_port'] and r['automatic_promotions']==0
    for p in [r['implementation'],*r['dependencies'],*r['evidence']]:assert pin(ROOT/p['path'])==p
declared=json.loads((ROOT/'campaign-code/theory392/root/experiments/service-validation-v1.json').read_text())
calls=[]
for row in declared['rows']:
    p=ROOT/row['input']['path'];cmd=['./campaign-code/theory361/run-python.sh','campaign-code/theory392/root/retained_scale_service_v1.py','--input',str(p)]
    cp=subprocess.run(cmd,cwd=ROOT,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'),capture_output=True,text=True,timeout=120)
    out=OUT/(row['name']+'-independent-output-v1.json');out.write_text(cp.stdout)
    d=json.loads(cp.stdout);old=json.loads((ROOT/row['output']['path']).read_text())
    assert cp.returncode==row['returncode'] and d==old
    calls.append(dict(name=row['name'],input=pin(p),output=pin(out),returncode=cp.returncode,status=d['status'],identical_declared_mathematical_output=True))
    print(row['name'],d['status'],flush=True)
# A fresh depth4 state checks the upper resource boundary and nonuniform state.
extra={'schema':'Theory392CylinderTowerInput-v1','depth':4,'initial':['1/7','6/7'],'transition':[['2/11','9/11'],['3/13','10/13']]}
p=OUT/'fresh-depth4-input-v1.json';p.write_text(json.dumps(extra)+'\n')
cp=subprocess.run(['./campaign-code/theory361/run-python.sh','campaign-code/theory392/root/retained_scale_service_v1.py','--input',str(p)],cwd=ROOT,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'),capture_output=True,text=True,timeout=120)
d=json.loads(cp.stdout);assert cp.returncode==0 and d['result']['martingale_detail_ranks']==[1,1,2,4,8] and len(d['result']['nodes'])==15
op=OUT/'fresh-depth4-output-v1.json';op.write_text(cp.stdout)
calls.append(dict(name='fresh-depth4',input=pin(p),output=pin(op),returncode=0,status='checked',detail_ranks=[1,1,2,4,8],nodes=15))
(OUT/'service-review-v1.json').write_text(json.dumps(dict(schema='Theory392GeometryRootServiceReview-v1',registry=pin(registry),automatic_promotions=0,root_admission=False,reviewed_service_ids=[r['id'] for r in services],calls=calls,all_declared_11_calls_reproduced=True,fresh_changed_boundary_call=True,public_dispatcher_admission_not_forged=True),indent=2)+'\n')
