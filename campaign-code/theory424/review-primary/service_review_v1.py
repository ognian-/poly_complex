"""Changed-input and hostile black-box review of the actual C49 cycle service."""
import json,pathlib,subprocess,sys,hashlib
D=pathlib.Path(__file__).resolve().parent
ROOT=D.parent/'root';svc=ROOT/'c49_marked_cycle_service_v1.py'
data=json.loads((ROOT/'ns-ribbon-homology-output-v2.json').read_text());J=data['basis_intersection']
i,j=next((i,j) for i in range(98) for j in range(i+1,98) if J[i][j]==1)
base=dict(schema='Theory424C49MarkedCycleRequest-v1',receiver='actual-C49-geometric-basis-v2',left=[[i,2],[j,4]],right=[[j,3]],deck=[1,2,2])
cases=[('changed',base,0),('zero-left',dict(base,left=[]),0),('negative-index',dict(base,left=[[-1,1]]),2),('boolean-coefficient',dict(base,left=[[i,True]]),2),('noncanonical-deck',dict(base,deck=[0,3,0]),2),('original134',dict(base,receiver='original134'),2),('rational-coefficient',dict(base,left=[[i,0.5]]),2),('duplicate-coordinate',dict(base,left=[[i,1],[i,2]]),2)]
rows=[]
for name,request,code in cases:
    path=D/('service-'+name+'-request-v1.json');path.write_text(json.dumps(request)+'\n')
    p=subprocess.run([sys.executable,str(svc),str(path)],text=True,capture_output=True)
    result=json.loads(p.stdout);assert p.returncode==code,(name,p.stdout,p.stderr)
    if code==0:
        assert result['integral_intersection']==(6 if name=='changed' else 0)
        assert result['left_lattice_content']==(2 if name=='changed' else 0)
        assert result['right_lattice_content']==3
        assert result['native_composable'] is False and result['automatic_promotions']==0
    (D/('service-'+name+'-response-v1.json')).write_text(p.stdout)
    rows.append(dict(case=name,exit_code=p.returncode,status=result['status']))
for name,raw in [('duplicate-json','{"schema":1,"schema":2}'),('nonfinite-json','{"x":NaN}')]:
    path=D/('service-'+name+'-request-v1.json');path.write_text(raw+'\n')
    p=subprocess.run([sys.executable,str(svc),str(path)],text=True,capture_output=True)
    assert p.returncode==2 and json.loads(p.stdout)['status']=='guard-rejected'
    (D/('service-'+name+'-response-v1.json')).write_text(p.stdout)
    rows.append(dict(case=name,exit_code=p.returncode,status='guard-rejected'))
out=dict(schema='Theory424C49ServiceIndependentReview-v1',status='PASS',automatic_promotions=0,source_sha256=hashlib.sha256(svc.read_bytes()).hexdigest(),basis_sha256=hashlib.sha256((ROOT/'ns-ribbon-homology-output-v2.json').read_bytes()).hexdigest(),independently_known_pairing=6,rows=rows,authority='advisory checked instances in reviewed integral basis; separately callable only')
(D/'service-review-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
