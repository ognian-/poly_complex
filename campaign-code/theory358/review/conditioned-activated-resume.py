"""Run the frozen registry-only harness without rewriting historical evidence."""
from hashlib import sha256
from pathlib import Path
import importlib.util
import json
import sys

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
ACTIVATED_SHA='020e39beb680f1cac00cf20731f6d97c7d57f1580c0ac7cecd5ab7fc0402844a'


def main():
    frozen=json.loads((OUT/'conditioned-preactivation-freeze.json').read_text())
    for row in frozen['files']:
        assert sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
    location=OUT/'conditioned-halo-probes.py'
    spec=importlib.util.spec_from_file_location('t358_frozen_conditioned_halo',location)
    module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module)
    sys.path.insert(0,str(ROOT/'apoly'))
    import theory358_services as services
    assert services.DEPENDENCY_SHA==ACTIVATED_SHA
    services.verify()
    names={'conditioned-halo-packet.json':'conditioned-activated-packet.json',
        'conditioned-interface-scans.json':'conditioned-activated-interface-scans.json',
        'conditioned-registered-executions.json':'conditioned-activated-registered-executions.json',
        'conditioned-constructor-controls.json':'conditioned-activated-controls.json'}
    def rewrite_refs(value):
        if type(value) is dict:return {k:rewrite_refs(v) for k,v in value.items()}
        if type(value) is list:return [rewrite_refs(v) for v in value]
        if type(value) is str:
            for old,new in names.items():value=value.replace(old,new)
        return value
    def append_save(name,value):
        if name.endswith('-probe.json'):
            proposed=json.dumps(value,sort_keys=True,indent=2)+'\n'
            assert (OUT/name).read_text()==proposed,'cached historical positive changed: '+name
            return
        assert name in names,name
        value=rewrite_refs(value)
        if name=='conditioned-halo-packet.json':
            assert value['root358_activation_guard'] is None
            assert value['actual_registered_constructor_executions']==7
            assert value['bounds']['interface_scans']==19
            value['reused_frozen_positive_cases']=value.pop('positive_native_constructor_calls')
            value['resumed_direct_positive_constructor_calls']=0
            value['activated_registry_checker_calls']=7
            value['root_reviewed_activation_sha256']=ACTIVATED_SHA
            value['run_mode']='registry-only; seven prepared raw inputs/checker1; historical15 direct positives read without replay'
            value['preactivation_freeze_sha256']=sha256((OUT/'conditioned-preactivation-freeze.json').read_bytes()).hexdigest()
            value['runtime_pins']=[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in (
                'theory358-runtime-dependencies.json','apoly/theory358_services.py',
                'apoly/theory358_interfaces.py','search-current.json','search-manual.md')]
        destination=OUT/names[name]
        assert not destination.exists(),'append-only destination already exists: '+str(destination)
        destination.write_text(json.dumps(value,sort_keys=True,indent=2)+'\n')
    module.save=append_save
    sys.argv=[str(location),'--registry-only']
    module.main()
    for row in frozen['files']:
        assert sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
    assert sha256((ROOT/services.DEPENDENCY_PATH).read_bytes()).hexdigest()==ACTIVATED_SHA
    services.verify()


if __name__=='__main__':main()
