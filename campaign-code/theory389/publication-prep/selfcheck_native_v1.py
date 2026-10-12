"""Native admission and declaration controls using a temporary root only."""
from copy import deepcopy
from pathlib import Path
import json
import tempfile
import publication_io_v1 as io
from native_admission_v1 import (validate_native,native_declarations,install_configuration,
    REQUIRED_DEPENDENCIES,RULE_BINDINGS,ENTRYPOINT,INTERFACE)

PATH='campaign-code/theory389/root/native-composition-admission-v1.json'

def run():
    original_root=io.ROOT;checks=[]
    def ok(name,test):
        assert test,name
        checks.append(name)
    def reject(name,fn):
        try:fn()
        except (ValueError,KeyError,TypeError,FileNotFoundError):checks.append(name)
        else:raise AssertionError(name+' accepted')
    try:
        with tempfile.TemporaryDirectory(prefix='theory389-native-publication-') as tmp:
            io.ROOT=Path(tmp)
            def install(path,value):
                target=io.ROOT/path;target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(io.data(value));return io.pin(path)
            deps=[install(p,dict(synthetic_dependency=p)) for p in sorted(REQUIRED_DEPENDENCIES)]
            evidence=[install('campaign-code/theory389/review/math.json',dict(status='PASS')),
                      install('campaign-code/theory389/review/runtime.json',dict(status='PASS'))]
            admitted=dict(schema='Theory389NativeCompositionAdmission-v1',root_adjudicated=True,
                automatic_promotions=0,status='ADMITTED-NATIVE-COMPOSITION',rules=[r[0] for r in RULE_BINDINGS],
                interfaces=[INTERFACE],raw_types=['EulerRequest388'],entrypoint=ENTRYPOINT,
                dependencies=deps,evidence=evidence,mathematical_review=evidence[0],runtime_review=evidence[1])
            contract=dict(new_native_rules=3,new_native_interfaces=1,native_composition_admission=install(PATH,admitted))
            ok('separately pinned native admission accepted',validate_native(contract)==admitted)
            for name,mutate in [
                ('missing root admission rejected',lambda a:a.update(root_adjudicated=False)),
                ('truthy root admission rejected',lambda a:a.update(root_adjudicated=1)),
                ('promotion rejected',lambda a:a.update(automatic_promotions=1)),
                ('boolean promotion flag rejected',lambda a:a.update(automatic_promotions=False)),
                ('pending admission rejected',lambda a:a.update(status='PENDING')),
                ('wrong rule rejected',lambda a:a['rules'].append('invented')),
                ('raw certificate rejected',lambda a:a['raw_types'].append('BetaInterval388')),
                ('different entrypoint rejected',lambda a:a.update(entrypoint='apoly/current_atlas_search_qualified.py')),
                ('missing dependency rejected',lambda a:a['dependencies'].pop()),
                ('duplicate dependency rejected',lambda a:a['dependencies'].append(a['dependencies'][0])),
                ('missing math review rejected',lambda a:a.pop('mathematical_review')),
                ('missing runtime review rejected',lambda a:a.pop('runtime_review')),
                ('same review twice rejected',lambda a:a.update(runtime_review=a['mathematical_review'])),
                ('changed evidence digest rejected',lambda a:a['evidence'][0].update(sha256='0'*64))]:
                trial=deepcopy(admitted);mutate(trial)
                c=dict(contract,native_composition_admission=install(PATH,trial))
                reject(name,lambda c=c:validate_native(c))
            contract['native_composition_admission']=install(PATH,admitted)
            reject('unsupported native counts rejected',lambda:validate_native(dict(contract,new_native_rules=4)))
            reject('missing native exact pin rejected',lambda:validate_native(dict(new_native_rules=3,new_native_interfaces=1)))
            reject('stale admission hash rejected',lambda:validate_native(dict(contract,native_composition_admission=dict(contract['native_composition_admission'],sha256='0'*64))))
            ok('no native declarations without native admission',validate_native(dict(new_native_rules=0,new_native_interfaces=0)) is None)
            reject('zero counts cannot silently carry native admission',lambda:validate_native(dict(contract,new_native_rules=0,new_native_interfaces=0)))
            rules,interfaces=native_declarations(contract,admitted)
            ok('three rules plus one typed interface serialized',len(rules)==3 and len(interfaces)==1)
            ok('native declarations retain exact arrows and388 origins',[(r['name'],r['input_sorts'][0],r['output_sort'],r['native_binding']['callback'],r['origin']) for r in rules]==list(RULE_BINDINGS))
            ok('all native rows pin separate root admission',all(r['root_admission']==contract['native_composition_admission'] and r['semantic_executable'] is True and r['registration_campaign']==389 for r in rules+interfaces))
            ok('interface retains full three-step expansion',interfaces[0]['expansion']=={'rule':RULE_BINDINGS[2][0],'arguments':[{'rule':RULE_BINDINGS[1][0],'arguments':[{'rule':RULE_BINDINGS[0][0],'arguments':[{'slot':0}]}]}]})
            cfg=dict(backend='unchanged-owner',data={'atlas':'inherited'},runtime_revision={'native_rules':427,'native_interfaces':439})
            old=deepcopy(cfg);install_configuration(cfg,contract,admitted,dict(native_rules=427,native_interfaces=439))
            ok('entrypoint changes with honest component union counts',cfg['entrypoint']==ENTRYPOINT and cfg['native_composition_extension']['current_entrypoint_rule_union']==430 and cfg['native_composition_extension']['current_entrypoint_interface_union']==440)
            ok('Source owner data and counts preserved',all(cfg[k]==old[k] for k in old))
            changed=dict(native_rules=500,native_interfaces=600)
            cfg2=install_configuration(deepcopy(old),contract,admitted,changed)
            ok('union counts derive from capture not historical literals',cfg2['native_composition_extension']['current_entrypoint_rule_union']==503 and cfg2['native_composition_extension']['current_entrypoint_interface_union']==601)
    finally:io.ROOT=original_root
    if (io.ROOT/PATH).exists():
        contract=dict(new_native_rules=3,new_native_interfaces=1,native_composition_admission=io.pin(PATH))
        ok('actual root admission passes read-only serializer compatibility',validate_native(contract)['status']=='ADMITTED-NATIVE-COMPOSITION')
    return dict(status='PASS',checks=checks,authoritative_writes=0,automatic_promotions=0,
        authority='Engineering serialization only; fixture admission is never repository mathematical admission')

if __name__=='__main__':print(json.dumps(run(),indent=2))
