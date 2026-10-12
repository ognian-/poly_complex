"""Exercise draft dispatcher primitives without installing an admission."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('public_dispatch',ROOT/'apoly/checked_source_service.py')
dispatch=importlib.util.module_from_spec(spec);spec.loader.exec_module(dispatch)

def main():
    services=json.loads((HERE/'candidate-services-v1.json').read_text())['services']
    cases=[]
    for row in services:
        for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:dispatch.read_pin(ref)
        for kind,expect in [('positive','checked'),('changed','checked'),('hostile','guard-rejected')]:
            inp=json.loads((ROOT/row[kind+'_example']['path']).read_text())
            result,code=dispatch.execute(row,inp)
            assert result['status']==expect,(row['id'],kind,result)
            path=HERE/(row['id']+'-'+kind+'-draft-dispatch-v1.json')
            assert not path.exists();path.write_text(json.dumps(result,indent=2)+'\n')
            cases.append(dict(service=row['id'],case=kind,status=result['status'],returncode=code,
                              output=path.relative_to(ROOT).as_posix()))
        base=json.loads((ROOT/row['positive_example']['path']).read_text())
        key='zeta_power' if 'zeta_power' in base else 'depth'
        for name,value in [('boolean',True),('fraction',1.5),('string','2')]:
            bad=dict(base);bad[key]=value
            result,code=dispatch.execute(row,bad)
            assert result['status']=='guard-rejected' and code==2
            cases.append(dict(service=row['id'],case=name,status=result['status'],returncode=code,
                              reason=result['output']['reason']))
        bad=dict(base,extra='unadmitted')
        result,code=dispatch.execute(row,bad)
        assert result['status']=='guard-rejected' and code==2
        cases.append(dict(service=row['id'],case='extra-key',status=result['status'],returncode=code))
    out=dict(schema='Theory386RootDraftDispatcherChecks-v1',status='PASS',automatic_promotions=0,
             registry_installed=False,public_admission_claimed=False,invocation='actual execute primitive on pinned unadmitted contract',
             cases=cases)
    p=HERE/'draft-dispatch-checks-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',cases=len(cases),registry_installed=False)))

if __name__=='__main__':main()
