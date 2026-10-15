"""Actual standalone/backend Witt calls and isolated dependency hostiles."""
from common_v1 import *
import sys,subprocess,copy,time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
from strict_adapter_v1 import run

def main():
    suite=read(D/'witt-fvr-frozen-suite-v3.json');s=suite['service']
    def invoke(case):
        checked(case['input']);cmd=['python3','-B',s['implementation']['path'],'--input',case['input']['path']]
        start=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=s['timeout_seconds'])
        out=json.loads(p.stdout);assert p.returncode==case['expected_exit_code'],(case['name'],p.returncode,out,p.stderr)
        if p.returncode==0:
            assert out['schema']==s['output_schema']and out['status']=='PASS' and out['native_composable']is False
            assert out['source'] and out['target'],(case['name'],'fresh input should have nonzero source and target')
            assert all(x['map_commutes']is True for x in out['trace'])
        else:assert out['status']=='GUARD_REJECTED'
        receipt=put('responses/witt-fvr-'+case['name']+'-v3.json.gz',dict(command=cmd,exit_code=p.returncode,output=out,stderr=p.stderr.decode(),wall_seconds=time.monotonic()-start))
        return dict(case=case['name'],input=case['input'],exit_code=p.returncode,status=out['status'],response=receipt,
            output_sha256=sha256(json.dumps(out,sort_keys=True).encode()).hexdigest())
    with ThreadPoolExecutor(max_workers=4)as pool:rows=list(pool.map(invoke,suite['cases']))
    backend=[]
    for case in suite['cases']:
        if case['name']not in ['positive','changed','wrong-ring','level-crossing']:continue
        out,code=core.execute(s,qualified.strict_input(checked(case['input'])));out=qualified.qualify_result(out,None)
        assert code==case['expected_exit_code']and out['status']==('checked'if code==0 else'guard-rejected')
        backend.append(dict(case=case['name'],exit_code=code,response=put('responses/backend-witt-fvr-'+case['name']+'-v3.json.gz',out)))
    manifest=read(s['dependency_manifest']['path']);original=next(r for r in manifest['dependencies']if r['path']==manifest['entrypoint'])
    fixture=D/'dependency-fixtures/witt-fvr-changed-v3.py';fixture.parent.mkdir(exist_ok=True);fixture.write_bytes(checked(original)+b'\n# changed fixture\n')
    stale=dict(original,path=str(fixture.relative_to(ROOT)))
    bad=copy.deepcopy(manifest);bad['entrypoint']=stale['path'];bad['dependencies']=[stale if x==original else x for x in bad['dependencies']]
    m=put('dependency-fixtures/witt-fvr-stale-v3.json',bad);guards=[]
    for name,digest in [('copied-source-change',m['sha256']),('copied-manifest-change','0'*64)]:
        try:run(m['path'],digest,s['runtime_changed']['path'])
        except ValueError as exc:guards.append(dict(case=name,rejected=True,reason=str(exc)))
        else:raise AssertionError(name)
    contracts=read(D/'candidate-service-contract-proposals-v3.json');reg=read(D/'proposed-service-registry-v3.json')
    cap=read('campaign-code/theory416/publication-engineering/opening-capture-advisory-v1.json');old=read(cap['checked_service_prefix']['path'])
    assert len(reg['services'])==276 and reg['services'][:270]==old['services']and reg['services'][270:]==contracts['services']
    assert contracts['services'][:5]==read(D/'candidate-service-contract-proposals-v2.json')['services']
    put('witt-runtime-audit-v3.json',dict(schema='Theory416WittRuntimeAudit-v1',status='PASS',frozen_suite=pin(D/'witt-fvr-frozen-suite-v3.json'),
        standalone_cases=rows,backend_cases=backend,dependency_guards=guards,standalone_calls=len(rows),backend_calls=len(backend),
        changed_valid_requests=2,semantic_hostiles=8,parser_hostiles=6,source_implementation_credit_here=0,
        exact270_prefix_and_five_contracts_preserved=True,proposed_total=276,automatic_promotions=0,
        remaining='Independent source/initiality/ideal-sufficiency review and root admission; no dt/full/derived/solid/native claim.'))
    print('PASS16 fresh standalone calls,4 actual backend calls,2 copied dependency guards; prefix270+6=276')

if __name__=='__main__':main()
