"""Candidate admission is private; validate exact component and inherited identities."""
from common_v1 import *
import sys,copy,subprocess
sys.path.insert(0,str(ROOT/'apoly'))
import current_atlas_search_416 as router
import native_suite_v2 as suite

def main():
    review=read(D/'native-review-v2.json')
    deps=review['dependencies'][:]
    for p in ['campaign-code/theory416/runtime/current_atlas_search_416.py','apoly/current_atlas_search_415.py','apoly/current_atlas_search_389.py','apoly/theory261_search.py']:
        if p not in {x['path']for x in deps}:deps.append(pin(p))
    doc=dict(schema='Theory416NativeCompositionAdmission-v1',status='CANDIDATE-NATIVE-COMPOSITION',root_adjudicated=False,automatic_promotions=0,
        component='RecorderContinuation114_416',entrypoint='apoly/current_atlas_search_416.py',component_entrypoint=router.CANDIDATE_COMPONENT,
        rules=router.RULES,interfaces=[router.INTERFACE],raw_types=router.RAWS,engine_contract_digest=review['engine_contract_digest'],
        dependencies=deps,evidence=[pin(D/'source-read-v1.json'),pin(D/'native-review-v2.json')],mathematical_review=None,runtime_review=None,public_router_review=None)
    router.validate_admission(doc,candidate=True)
    candidate=put('native/candidate-admission-v2.json',doc)
    C=router.component(doc);eng=C.engine(suite.given());router.verify_engine(eng,doc)
    cfg=read(D/'search-current-snapshot-v1.json');cfg[router.CONFIG_KEY]=dict(component='RecorderContinuation114_416',admission=candidate,automatic_promotions=0)
    cfgref=put('native/candidate-public-config-v2.json',cfg)
    g=put('native/public-ready-given-v1.json',suite.given());q=put('native/public-ready-request-v1.json',dict(interface=router.INTERFACE,inputs=['checkpoint','divisor']));goal=put('native/public-ready-goal-v1.json',suite.goal())
    cmd=['python3','-B',str(D/'current_atlas_search_416.py'),'--config',cfgref['path'],'native','--given',g['path'],'--request',q['path']]
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True)
    assert p.returncode==2 and b'Unadmitted' in p.stderr,(p.stdout,p.stderr)
    cli=put('native/public-candidate-rejection-v2.json',dict(command=cmd,exit_code=p.returncode,stdout=p.stdout.decode(),stderr=p.stderr.decode()))
    rows=[]
    for name,mutate in [('boolean-authority',lambda x:x.update(automatic_promotions=False)),('wrong-rules',lambda x:x.update(rules=x['rules'][:1])),
        ('raw-product-injection',lambda x:x['raw_types'].append('ResumedIntegerProduct416')),('missing-contract',lambda x:x.pop('engine_contract_digest')),
        ('duplicate-dependency',lambda x:x['dependencies'].append(x['dependencies'][0])),('changed-dependency',lambda x:x['dependencies'][0].update(sha256='0'*64))]:
        bad=copy.deepcopy(doc);mutate(bad)
        try:router.validate_admission(bad,candidate=True)
        except(ValueError,KeyError)as exc:rows.append(dict(case=name,rejected=True,reason=str(exc)))
        else:raise AssertionError(name)
    for sort in ['ResumedIntegerProduct416','PrincipalPower114_416','Source','RecordedIntegerProduct415']:
        objects=suite.given();objects[0]['type']=sort
        try:C.engine(objects)
        except Exception as exc:rows.append(dict(case='raw-'+sort,rejected=True,reason=str(exc)))
        else:raise AssertionError('raw injection '+sort)
    args=type('Args',(),dict(command='native',catalogue=False,execute=True,max_steps=2,checker_budget=2,reviewer='Theory416-private-router-review',evidence='candidate frozen cases'))()
    out=router.run_component(args,doc,(read(q['path']),read(g['path']),read(goal['path'])))
    assert out['result']['status']=='constructed'
    private=put('native/private-router-execution-v2.json.gz',out)
    put('router-guard-audit-v2.json',dict(schema='Theory416RouterGuardAudit-v1',status='PASS',automatic_promotions=0,checks=rows,
        candidate_admission=candidate,public_candidate_cli=cli,private_candidate_execution=private,
        inherited_router_chain=['apoly/current_atlas_search_415.py','apoly/current_atlas_search_389.py'],inherited_Source_rules=427,inherited_Source_interfaces=439,
        inherited_Euler389_rules=3,inherited_Euler389_interfaces=1,inherited_Recorder415_rules=2,inherited_Recorder415_interfaces=1,
        current_admitted_union=dict(rules=432,interfaces=441),candidate_union=dict(rules=434,interfaces=442),local_supporting_engine_rules=24,local_supporting_engine_interfaces=33,
        public_installation_performed=False,independent_public_router_review_required=True))
    print('PASS private candidate execution and',len(rows)+1,'admission/raw/CLI guards')

if __name__=='__main__':main()
