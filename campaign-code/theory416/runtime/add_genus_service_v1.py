"""Append fifth candidate without changing the frozen first four contracts."""
from common_v1 import *
import copy
MK='campaign-code/theory416/root/marking/'
RT='campaign-code/theory416/runtime/'

def main():
    before=read(D/'candidate-service-contract-proposals-v1.json')
    old=read(D/'proposed-service-registry-v1.json')
    deps=closure([RT+'genus_one_adapter_v1.py',RT+'common_v1.py',MK+'genus_one_pencil_v1.py',MK+'catalog_principal114_v1.py',
        MK+'principal114-dependencies-v1.json',MK+'principal114-compilation-v1.json','campaign-code/theory415/root/marking/ns-gluing-probe-v1.json',
        MK+'genus-one-pencil-source-question-v1.json','campaign-code/theory361/run-python.sh'])
    man=dict(family='genus-one-pencil',entrypoint=RT+'genus_one_adapter_v1.py',function='construct',input_schema='Theory416GenusOnePencilRequest-v1',
        output_schema='Theory416GenusOnePencilResponse-v1',max_input_bytes=20000,dependencies=deps)
    ref=put('genus-one-pencil-dependencies-v1.json',man)
    wrapper=D/'genus_one_pencil_service_v1.py'
    wrapper.write_text('from strict_adapter_v1 import main\nif __name__ == "__main__":\n    raise SystemExit(main('+repr(ref['path'])+','+repr(ref['sha256'])+'))\n')
    req=read(MK+'genus-one-pencil-request-7-v1.json');hostile=read(MK+'genus-one-pencil-request-0-v1.json')
    row={k:man[k]for k in ['family','entrypoint','function','input_schema','output_schema','max_input_bytes']}
    row.update(id='t416-genus-one-pencil-checked-v1',name='Theory416 actual genus-one pencil frame and multisection',environment='sage',timeout_seconds=180,
        implementation=pin(wrapper),dependency_manifest=ref,dependencies=[pin(D/'strict_adapter_v1.py'),pin(D/'common_v1.py'),ref]+deps,
        evidence=[pin(MK+'genus-one-pencil-source-question-v1.json')],arguments=['--input','{input}'],capability='checked-instance',
        native_source_port=False,native_composable=False,automatic_promotions=0,authority='Candidate checked instance; fresh marking/runtime review and root admission required.',
        guards=['Fixed original K3 and assumed full NS18 at a=2; genuine192-coordinate relation with an actual principal114 recipe.',
            'Nonzero positive primitive square-zero class and geometrically disjoint zero/pole supports. No section inferred; divisibility and actual named multisection remain explicit.',
            'Integral frame Fperp/ZF, no section-dependent Mordell-Weil assertion; no original Work2 period/cochain comparison.'],
        runtime_changed=put('requests/genus-one-pencil-changed-v1.json',req),hostile=put('requests/genus-one-pencil-hostile-v1.json',hostile))
    services=before['services']+[row]
    assert services[:4]==before['services']
    put('candidate-service-contract-proposals-v2.json',dict(before,services=services,previous=pin(D/'candidate-service-contract-proposals-v1.json')))
    reg=copy.deepcopy(old);reg['services'].append(row);reg['new_services']=5;reg['previous_candidate']=pin(D/'proposed-service-registry-v1.json')
    put('proposed-service-registry-v2.json',reg)
    suite=read(D/'detached-suite-v1.json');malformed=suite['malformed_cases'][:]
    raw=json.dumps(req)
    for name,text in dict(duplicate=raw[:-1]+',"schema":"'+man['input_schema']+'"}',nonfinite='{"schema":"'+man['input_schema']+'","x":NaN}',
            extra=json.dumps(dict(req,unannounced=True)),oversize=' '*20001,deep='['*20+'0'+']'*20,wrong_schema=json.dumps(dict(req,schema='UnverifiedNativeOutput416'))).items():
        p=D/'requests'/('genus-one-pencil-'+name+'-v1.json');p.write_text(text+'\n');malformed.append(dict(id='genus-one-pencil-'+name,family='genus-one-pencil',input=pin(p)))
    put('detached-suite-v2.json',dict(suite,contracts=pin(D/'candidate-service-contract-proposals-v2.json'),malformed_cases=malformed))
    print('Appended fifth service; 270 inherited + 5 =275, original four contracts byte-equivalent')

if __name__=='__main__':main()
