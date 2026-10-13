"""Additive continuation: deep JSON may parse; exact input schema still rejects it."""
from runtime_review_v1 import *
def run():
    cp,rows,cap,cfg,old=load();by={r['id']:r for r in rows}
    suite=json.loads((D/'frozen-cases-v1.json').read_text())
    refs=json.loads((D/'input-pins-v1.json').read_text())['pins']
    for p in refs:core.read_pin(p)
    results=[]
    for c in suite['cases']:
        path=D/'outputs'/(c['id']+'.json');saved=json.loads(path.read_text())
        assert saved['result']['status']==c['expected']
        results.append(dict(id=c['id'],service=c['service'],status=saved['result']['status'],output=pin(path)))
    parsers=[]
    for row in rows:
        for c in suite['raw_parser_controls']:
            raw=core.read_pin(c['input'])
            try:
                if len(raw)>row['max_input_bytes']:raise ValueError('Input byte budget')
                core.execute(row,qualified.strict_input(raw))
            except (ValueError,UnicodeError,RecursionError) as e: reason=str(e)
            else:raise AssertionError('Parser hostile accepted')
            cmd=[sys.executable,row['implementation']['path'],'--input',c['input']['path']]
            p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=30)
            out=json.loads(p.stdout)
            assert p.returncode==2 and out['status']=='guard-rejected' and not p.stderr,(cmd,p.stdout,p.stderr)
            parsers.append(dict(service=row['id'],case=c['id'],input=c['input'],command=cmd,
                public_preflight_rejection=reason,direct_output=out,exit_code=p.returncode))
    dependencies=[]
    for row in rows:
        for ref in [row['implementation'],*row['dependencies']]:
            for field,value in [('sha256','0'*64),('bytes',ref['bytes']+1),('path','../outside-repository')]:
                bad=dict(ref,**{field:value})
                try:core.read_pin(bad)
                except (ValueError,OSError) as e:reason=str(e)
                else:raise AssertionError('Changed dependency accepted')
                dependencies.append(dict(service=row['id'],original=ref,changed_field=field,rejection=reason))
    publics=[]
    for row in rows:
        cmd=[sys.executable,'apoly/checked_source_service_qualified.py','--config',cap['current_search']['path'],
             'execute',row['id'],'--input',row['positive_example']['path']]
        p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=60)
        out=json.loads(p.stderr)
        assert p.returncode==2 and out['reason']=='Unknown exact checked-service identity',(p.stdout,p.stderr)
        publics.append(dict(command=cmd,exit_code=p.returncode,output=out))
    proposal=copy.deepcopy(old)
    for k in ('candidate_registry','current_authority_decision'):proposal.pop(k,None)
    proposal.update(services=[*old['services'],*rows],previous_registry=cap['checked_service_prefix'],
        inherited_services=198,new_services=2,root_admission_pending=True,root_adjudicated=False,
        runtime_review_only=True,current_admission_status='CANDIDATE-RUNTIME-REVIEW-ONLY',automatic_promotions=0)
    assert proposal['services'][:198]==old['services']
    reg=save('proposed-service-registry-v1.json',proposal)
    for p in refs:core.read_pin(p)
    save('runtime-results-v1.json',dict(schema='Theory398ProspectiveRuntimeResults-v1',status='PASS',
        contracts=pin(cp),suite=pin(D/'frozen-cases-v1.json'),proposed_service_registry=reg,
        cases=results,case_count=len(results),status_counts=dict(Counter(x['status'] for x in results)),
        raw_parser_controls=parsers,dependency_controls=dependencies,public_unadmitted_controls=publics,
        inherited_rows_preserved_exactly=198,automatic_promotions=0,public_admission_performed=False,
        registry_mutated=False,semantic_qualification='Requested rational fibre is not asserted to be the exact original-law fibre.'))
    print('PASS',len(results),'runtime cases;',len(parsers),'parser;',len(dependencies),'dependency;2 unadmitted')

if __name__=="__main__":run()
