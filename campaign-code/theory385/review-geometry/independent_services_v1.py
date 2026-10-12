"""Review the proposed normalized contract via the real candidate dispatcher."""
from pathlib import Path
import json,sys,copy,hashlib,subprocess
P=Path(__file__).resolve().parent;ROOT=P.parents[2];G=P.parent/'geometry';R=P.parent/'root'
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as dispatcher
row=json.loads((R/'k3-clifford-candidate-service-v1.json').read_text())
row.update(timeout_seconds=300,capability='checked-instance',native_source_port=False)
before={p.name:hashlib.sha256(p.read_bytes()).hexdigest()for p in G.iterdir()if p.is_file()}
checks=[]
for label,name,want in [('positive','positive','checked'),('changed','changed','checked'),('hostile-bool','hostile-bool','guard-rejected')]:
    inp=json.loads((R/f'k3-clifford-{name}-input-v2.json').read_text())
    result,code=dispatcher.execute(row,inp)
    assert result['status']==want,(label,result)
    if want=='checked':
        v=result['output'];r=v['result'];assert v['repository_files_written'] is False
        assert r['constructed_kernel_subspace_dimension']==19 and 'kernel_dimension'not in r
        frozen=G/f"k3-clifford-d{inp['d']}-matrices-v1.json.gz"
        assert r['matrix_archive_sha256']==hashlib.sha256(frozen.read_bytes()).hexdigest()
    (P/f'public-{label}-output-v1.json').write_text(json.dumps(result,indent=2)+'\n')
    checks.append(dict(label=label,status=result['status'],exit_code=code))
base=json.loads((R/'k3-clifford-positive-input-v2.json').read_text())
fresh=copy.deepcopy(base);fresh.update(d=2,t=list(range(-9,9)),u=-7,epsilon=-1)
(P/'public-fresh-input-v1.json').write_text(json.dumps(fresh,indent=2)+'\n')
result,code=dispatcher.execute(row,fresh);assert code==0 and result['status']=='checked'
assert result['output']['result']['r']==4
(P/'public-fresh-output-v1.json').write_text(json.dumps(result,indent=2)+'\n')
checks.append(dict(label='fresh-d2-mixed-t-negative-u-epsilon',status=result['status'],exit_code=code))
for label,inp in [('extra-key',dict(base,extra=1)),('wrong-schema',dict(base,schema='other')),('bool-t',dict(base,t=[True]+[0]*17)),('length',dict(base,t=[0]*17)),('oversize',dict(base,t=[0]*10000)),('bool-epsilon',dict(base,epsilon=True)),('float-u',dict(base,u=1.0))]:
    try:
        result,code=dispatcher.execute(row,inp)
        assert code==2 and result['status']=='guard-rejected',(label,result)
        checks.append(dict(label=label,status=result['status'],exit_code=code))
    except ValueError as exc:
        assert label in ['wrong-schema','oversize'];checks.append(dict(label=label,status='dispatcher-guard-rejected',reason=str(exc)))
# Raw duplicate input is checked at the wrapper transport before canonicalization.
raw=json.dumps(base)[:-1]+',"d":2}'
rp=P/'public-duplicate-input-v1.json';rp.write_text(raw)
c=subprocess.run(['./campaign-code/theory361/run-python.sh',row['implementation']['path'],'--input',str(rp)],cwd=ROOT,capture_output=True,text=True,timeout=20)
assert c.returncode==2 and json.loads(c.stdout)['status']=='guard-rejected'
checks.append(dict(label='raw-duplicate-key',status='guard-rejected',exit_code=2))
after={p.name:hashlib.sha256(p.read_bytes()).hexdigest()for p in G.iterdir()if p.is_file()}
assert before==after
(P/'independent-services-v1.json').write_text(json.dumps(dict(status='PASS',checks=checks,geometry_archive_unchanged=True,dispatch_entrypoint='apoly.checked_source_service.execute',candidate_admission=False,normalized_timeout_seconds=300,prepared_candidate_timeout_seconds=310,full_kernel_equality_requires_written_argument=True,automatic_promotions=0),indent=2)+'\n')
(P/'proposed-checked-services-reviewed-v1.json').write_text(json.dumps(dict(schema='Theory385GeometryReviewedCheckedServices-v1',services=[row],review_decision='accept-proposed-checked-instance-with-timeout-normalization',root_admission_required=True,automatic_promotions=0),indent=2)+'\n')
print('PASS candidate dispatcher',len(checks),'cases; no sealed packet changes')
