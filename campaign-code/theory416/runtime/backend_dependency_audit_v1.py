"""Actual backend on five candidates, plus copied-dependency refusal tests."""
from common_v1 import *
import sys,copy
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
from strict_adapter_v1 import run
from detached_audit_v1 import invoke

def main():
    services=read(D/'candidate-service-contract-proposals-v2.json')['services']
    reg=read(D/'proposed-service-registry-v2.json');cfg=read(D/'search-current-snapshot-v1.json')
    old=read(cfg['checked_source_services']['manifest']['path'])
    assert len(old['services'])==270 and reg['services'][:270]==old['services'] and len(reg['services'])==275
    assert len({r['id']for r in reg['services']})==275
    rows=[];guards=[]
    for s in services:
        for r in [s['implementation'],*s['dependencies'],*s['evidence']]:checked(r)
        for kind in ['runtime_changed','hostile']+(['bounded_partial']if'bounded_partial'in s else[]):
            request=qualified.strict_input(checked(s[kind]));out,code=core.execute(s,request);out=qualified.qualify_result(out,None)
            assert code==(2 if kind=='hostile'else 0),(s['family'],kind,out)
            assert out['status']==('guard-rejected'if kind=='hostile'else'checked'),(s['family'],kind,out['status'])
            rows.append(dict(family=s['family'],kind=kind,exit_code=code,response=put('responses/backend-'+s['family']+'-'+kind+'-v1.json.gz',out)))
        # Change a copied dependency, preserving the expected original hash.
        spec=read(s['dependency_manifest']['path'])
        original=next(r for r in spec['dependencies'] if r['path']==spec['entrypoint'])
        fixture=D/'dependency-fixtures'/(s['family']+'-changed.py');fixture.parent.mkdir(exist_ok=True)
        fixture.write_bytes(checked(original)+b'\n# adversarial changed verified source\n')
        stale=dict(original,path=str(fixture.relative_to(ROOT)))
        bad=copy.deepcopy(spec);bad['entrypoint']=stale['path'];bad['dependencies']=[stale if r==original else r for r in bad['dependencies']]
        m=put('dependency-fixtures/'+s['family']+'-stale-source.json',bad)
        try:run(m['path'],m['sha256'],s['runtime_changed']['path'])
        except ValueError as exc:
            assert 'changed dependency' in str(exc);guards.append(dict(family=s['family'],case='copied-source-change',rejected=True,reason=str(exc)))
        else:raise AssertionError('stale source accepted')
        try:run(m['path'],'0'*64,s['runtime_changed']['path'])
        except ValueError as exc:
            assert 'manifest' in str(exc);guards.append(dict(family=s['family'],case='copied-manifest-change',rejected=True,reason=str(exc)))
        else:raise AssertionError('stale manifest accepted')
    fifth=services[-1];extra=[]
    for case in read(D/'detached-suite-v2.json')['malformed_cases']:
        if case['family']=='genus-one-pencil':
            out=invoke(fifth,case['input'],'malformed-'+case['id']);assert out['exit_code']==2
            extra.append(dict(case=case['id'],**out))
    put('backend-compatibility-v1.json',dict(schema='Theory416BackendCompatibility-v1',status='PASS',rows=rows,automatic_promotions=0,
        inherited_count=270,new_count=5,total=275,exact_inherited_prefix=True,core_backend=pin('apoly/checked_source_service.py'),qualified_backend=pin('apoly/checked_source_service_qualified.py'),
        outer_checked_preserves_inner_partial=True,public_admission=False,public_config_mutated=False))
    put('dependency-audit-v1.json',dict(schema='Theory416DependencyAudit-v1',status='PASS',cases=guards,automatic_promotions=0,
        transitive_local_pre_post_pins=True,atomic_snapshot=False,ABA_history_monitor=False,original_files_mutated=False,
        caveat='Verified primary bytes are compiled, but nested imports still read live paths. Pre/post hashing does not prove absence of intervening ABA changes.'))
    put('genus-parser-audit-v1.json',dict(schema='Theory416GenusParserAudit-v1',status='PASS',cases=extra,automatic_promotions=0))
    print('PASS',len(rows),'actual backend calls;',len(guards),'copied dependency/manifest guards;',len(extra),'fifth parser guards')

if __name__=='__main__':main()
