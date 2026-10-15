"""Append a sixth checked instance while preserving sealed runtime contracts."""
from common_v1 import *
import copy

W='campaign-code/theory416/witt-execution/'

def main():
    old=read(D/'candidate-service-contract-proposals-v2.json')
    helper=read(W+'integration-helper-v1.json')
    question=put('witt-question-proposal-freeze-v3.json',dict(schema='Theory416RuntimeWittQuestionFreeze-v1',automatic_promotions=0,
        before_execution=True,producer_advisory=pin(W+'advisory-v1.json'),producer_seal=pin(W+'seal-v1.json'),integration_helper=pin(W+'integration-helper-v1.json'),
        question='Can the actual finite t-free q1 Witt F,V,R module computation run through the strict detached and current backend contracts on changed coefficients/operators, while rejecting altered rings, malformed data and invalid lengths?',
        proposal='One separately callable checked instance with pinned polynomial/initial-quotient and bounded ideal-sufficiency provenance. No native rule or new mathematical theorem.',
        changed_inputs=['Fresh mixed length4 FV coefficients','Fresh mixed length3 VF coefficients'],
        hostile_controls=['Wrong source ring','Boolean level/coefficient','Level-crossing word','Unknown operator','Coefficient bound','Word bound','Vector width','Duplicate/nonfinite/extra/deep/oversized/schema input','Copied implementation/manifest mutation'],
        authority='Producer mathematical review and root service admission remain separate; source implementation effort belongs to witt-execution.'))
    deps=closure([W+'witt_fvr_v1.py',W+'witt_service_v1.py',W+'derivations-v1.md',W+'source-to-execution-v1.json',W+'source-auxiliary-pins-v1.json'])
    spec=dict(family='witt-fvr',entrypoint=W+'witt_fvr_v1.py',function='evaluate',input_schema='Theory416WittFVRRequest-v1',
        output_schema='Theory416WittFVRResponse-v1',max_input_bytes=1048576,dependencies=deps)
    manifest=put('witt-fvr-dependencies-v3.json',spec)
    wrapper=D/'witt_fvr_service_v3.py'
    wrapper.write_text('from strict_adapter_v1 import main\nif __name__ == "__main__":\n    raise SystemExit(main('+repr(manifest['path'])+','+repr(manifest['sha256'])+'))\n')
    positive=dict(schema=spec['input_schema'],source_ring='F3[t,e]/(e^10)',target_ring='F3[t,d]/(d^27)',start_level=4,coefficients=[23,-11,5,7,-2,4,9,-13,6],word='FV')
    changed=dict(positive,start_level=3,coefficients=[13,-5,8,1,-7,2,6,11,-4],word='VF')
    hostiles={
        'wrong-ring':dict(positive,source_ring='F3[t,e]/(e^11)'),
        'boolean-level':dict(positive,start_level=True),
        'boolean-coefficient':dict(positive,coefficients=[True]+positive['coefficients'][1:]),
        'level-crossing':dict(positive,word='V'),
        'unknown-operator':dict(positive,word='FX'),
        'coefficient-bound':dict(positive,coefficients=[1000001]+positive['coefficients'][1:]),
        'word-bound':dict(positive,word='FV'*33),
        'vector-width':dict(positive,coefficients=positive['coefficients'][:-1])}
    cases=[]
    for name,request in [('positive',positive),('changed',changed),*hostiles.items()]:
        p=put('requests/witt-fvr-'+name+'-v3.json',request)
        cases.append(dict(name=name,input=p,expected_exit_code=0 if name in ['positive','changed']else 2))
    raw=json.dumps(positive)
    malformed={'duplicate':raw[:-1]+',"schema":"'+spec['input_schema']+'"}',
        'nonfinite':'{"schema":"'+spec['input_schema']+'","x":NaN}',
        'extra':json.dumps(dict(positive,unannounced=True)),'oversize':' '*(spec['max_input_bytes']+1),
        'deep':'['*20+'0'+']'*20,'wrong-schema':json.dumps(dict(positive,schema='UnverifiedWittNativeOutput'))}
    for name,text in malformed.items():
        p=D/'requests'/('witt-fvr-'+name+'-v3.json');p.write_text(text+'\n')
        cases.append(dict(name=name,input=pin(p),expected_exit_code=2))
    row={k:spec[k]for k in ['family','entrypoint','function','input_schema','output_schema','max_input_bytes']}
    row.update(id='t416-witt-fvr-finite-q1-checked-v3',name='Theory416 actual finite q1 Witt F V R',environment='python',timeout_seconds=60,
        implementation=pin(wrapper),dependency_manifest=manifest,dependencies=[pin(D/'strict_adapter_v1.py'),pin(D/'common_v1.py'),manifest]+deps,
        evidence=[pin(W+'advisory-v1.json'),pin(W+'derivations-v1.md'),pin(W+'source-to-execution-v1.json')],arguments=['--input','{input}'],
        capability='checked-instance',native_source_port=False,native_composable=False,automatic_promotions=0,
        authority='Exact bounded finite computation under the pinned source and ideal-sufficiency hypotheses; fresh independent mathematics/runtime review and root admission required.',
        guards=['Exact original ring map F3[t,e]/(e^10) to F3[t,d]/(d^27), e maps to d^3 and t maps to t.',
            'T-free q1 additive groups only; actual minimal additive FVR source closure of the original nine forms, chosen27-weight target envelope, not claimed target-minimal.',
            'Nine genuine integer coefficients bounded by1000000, genuine initial level1..4, word of at most64 F/V/R letters with every intermediate level1..4.',
            'Initial nine level4 forms are restricted to start_level before word execution; operator order is left to right.',
            'No arbitrary polynomial multiplication, dt, full Witt differential, derived PD/Nygaard or solid comparison map. No native composition.'],
        positive=cases[0]['input'],runtime_changed=cases[1]['input'],hostile=cases[2]['input'],source_implementation_owner='campaign-code/theory416/witt-execution',
        source_implementation_credit_here=0)
    services=old['services']+[row]
    assert services[:5]==old['services']
    put('candidate-service-contract-proposals-v3.json',dict(schema='Theory416CandidateServiceContractProposals-v1',services=services,
        previous=pin(D/'candidate-service-contract-proposals-v2.json'),root_adjudicated=False,root_admission_pending=True,mathematics_changed=False,
        producer_mathematics_owned_separately=True,automatic_promotions=0))
    reg=copy.deepcopy(read(D/'proposed-service-registry-v2.json'));reg['services'].append(row)
    reg.update(new_services=6,previous_candidate=pin(D/'proposed-service-registry-v2.json'),root_admission_pending=True,mathematics_changed=False)
    put('proposed-service-registry-v3.json',reg)
    put('witt-fvr-frozen-suite-v3.json',dict(schema='Theory416RuntimeWittFrozenSuite-v1',before_execution=True,question=question,service=row,cases=cases,
        actual_historical_services_replayed=0,automatic_promotions=0))
    print('Prepared sixth strict service; preserved270 prefix and five416 contracts; proposed276')

if __name__=='__main__':main()
