"""Actual CURRENT367 service/author memory controls without a Source owner.

Mutations are process-local only. Each fresh child builds the installed native
engine before poisoning, uses the installed service's own invariant checker,
restores the mutation, and requires the same service process to remain failed.
This does not claim live Source-owner pin/count/operation seal authority.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time
from types import MappingProxyType, ModuleType

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
CASES = ('service-port-count', 'service-port-output-sort', 'service-activation-SHA',
         'service-adapter-callable', 'service-adapter-code', 'service-helper-callable',
         'parser-code', 'author-clock-callable', 'author-import-helper-callable',
         'author-import-module-identity', 'author-mathematical-constant')

def read(path):
    path = Path(path)
    return json.loads((path if path.is_absolute() else ROOT/path).read_text())

def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT/path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def save_new(name, value):
    with (OUT/name).open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')

def check_freeze():
    frozen=read(OUT/'service-memory-freeze-v1.json')
    for ref in frozen['pins']:
        assert pin(ref['path']) == ref, ref['path']
    return frozen

def prepare():
    parent = read(OUT/'execution-refinement-freeze-v1.json')
    paths = {ROOT/ref['path'] for ref in parent['pins']}
    paths.update((Path(__file__).resolve(),ROOT/'apoly/theory367_interfaces.py',
                  ROOT/'apoly/theory367_ports.py',ROOT/'apoly/theory367_services.py'))
    for case in CASES:
        (OUT/('service-memory-'+case+'.stdout.json')).touch(exist_ok=False)
        (OUT/('service-memory-'+case+'.stderr.txt')).touch(exist_ok=False)
    save_new('service-memory-freeze-v1.json',dict(schema='Theory367ActualServiceMemoryControlsFreeze-v1',
        root_authorized=True, parent_operator_freeze=pin(OUT/'execution-refinement-freeze-v1.json'),
        input_path='campaign-code/theory367/runtime-prep/examples/t367-clock-normal_order_bound-anchored-inputs.json',
        independent_goal_path='campaign-code/theory367/runtime-prep/examples/t367-clock-normal_order_bound-anchored-live-goal.json',
        cases=list(CASES),pins=[pin(p)for p in sorted(paths)], automatic_promotions=0,
        native_constructor='actual installed theory367_interfaces.engine',
        Source_owner_constructed=False, per_case_primitive_checker_calls=0,
        scope='process-scoped service/author seal only; live-owner native pin/count/operation and Source guards require their separate owner evidence',
        already_tested_parser_replacement_replayed=False))

def child(case):
    frozen=check_freeze()
    sys.path.insert(0,str(ROOT/'apoly'))
    import theory367_services as services
    import theory367_ports as ports
    from theory367_interfaces import engine
    started=time.monotonic()
    native=engine(deepcopy(read(frozen['input_path'])))
    assert len(native._rules)==427 and len(native._interfaces)==439
    services.verify()
    native._verify()
    # Freeze/inspect the caller's independent goal without translation/execution.
    independent_goal=deepcopy(read(frozen['independent_goal_path']))
    assert independent_goal['label']=='original-weighted-angular-exact-arithmetic'
    assert services._SERVICE_FAILED is False and ports._AUTHOR_FAILED is False
    baseline_seconds=round(time.monotonic()-started,6)
    if case in ('service-port-count','service-port-output-sort'):
        original=ports.PORTS; changed=dict(original)
        if case=='service-port-count':changed.pop('reachability')
        else:changed['clock']=(changed['clock'][0],'forged-output-sort')
        ports.PORTS=MappingProxyType(changed)
        restore=lambda:setattr(ports,'PORTS',original)
    elif case=='service-activation-SHA':
        original=services.DEPENDENCY_SHA; services.DEPENDENCY_SHA='0'*64
        restore=lambda:setattr(services,'DEPENDENCY_SHA',original)
    elif case in ('service-adapter-callable','service-helper-callable'):
        name='clock' if case=='service-adapter-callable' else '_call'
        original=getattr(services,name);setattr(services,name,lambda *args,**kwargs:dict(forged=True))
        restore=lambda:setattr(services,name,original)
    elif case in ('service-adapter-code','parser-code'):
        target=services.clock if case=='service-adapter-code' else ports.rational
        original=target.__code__
        def forged(value,**kwargs):return 0
        target.__code__=forged.__code__
        restore=lambda:setattr(target,'__code__',original)
    elif case=='author-clock-callable':
        target=ports._AUTHORS['clock']; name='normal_order_bound';original=getattr(target,name)
        setattr(target,name,lambda *args,**kwargs:dict(forged=True))
        restore=lambda:setattr(target,name,original)
    elif case=='author-import-helper-callable':
        target=ports._AUTHORS['reachability'].C;name='ready_alignment';original=getattr(target,name)
        setattr(target,name,lambda *args,**kwargs:dict(forged=True))
        restore=lambda:setattr(target,name,original)
    elif case=='author-import-module-identity':
        target=ports._AUTHORS['reachability'].C;name=target.__name__
        assert name in ports._MODULES and sys.modules[name] is target
        sys.modules[name]=ModuleType(name)
        restore=lambda:sys.modules.__setitem__(name,target)
    elif case=='author-mathematical-constant':
        target=ports._AUTHORS['reachability'].R;original=deepcopy(target.INSTRUCTIONS)
        target.INSTRUCTIONS['i1']['e']=1
        restore=lambda:setattr(target,'INSTRUCTIONS',original)
    else:raise AssertionError(case)
    try:
        services.runtime_invariants()
    except ValueError as error:first=str(error)
    else:raise AssertionError('actual service seal accepted mutation: '+case)
    assert services._SERVICE_FAILED is True
    restore()
    try:
        services.verify()
    except ValueError as error:second=str(error)
    else:raise AssertionError('same actual service process autohealed: '+case)
    assert second=='failed finite service runtime; fresh initialization required'
    check_freeze()
    return dict(id=case, first_rejection=first,persistent_failure_after_restoration=second,
        baseline_native_rules=427,baseline_native_interfaces=439,baseline_initialization_seconds=baseline_seconds,
        primitive_checker_calls=0,certificate=False,automatic_promotions=0,
        Source_owner_constructed=False,authority='actual installed CURRENT367 process-scoped service/author memory seal only',
        live_Source_owner_guard_verified=False,process_memory_mutation_restored=True,
        globals_or_installed_files_mutated=False)

def run():
    check_freeze()
    def task(case):
        start=time.monotonic()
        completed=subprocess.run(['./campaign-code/theory361/run-python.sh',str(Path(__file__).relative_to(ROOT)),
            'child','--case',case],cwd=ROOT,capture_output=True,text=True,timeout=300)
        stdout=OUT/('service-memory-'+case+'.stdout.json');stderr=OUT/('service-memory-'+case+'.stderr.txt')
        assert stdout.stat().st_size==0 and stderr.stat().st_size==0
        stdout.write_text(completed.stdout);stderr.write_text(completed.stderr)
        assert completed.returncode==0,(case,completed.stderr)
        receipt=read(stdout);receipt.update(returncode=0,stdout=pin(stdout),stderr=pin(stderr),
            wall_seconds=round(time.monotonic()-start,6))
        print(json.dumps(receipt,sort_keys=True),flush=True)
        return receipt
    with ThreadPoolExecutor(max_workers=2)as pool:
        results=[future.result() for future in as_completed([pool.submit(task,c)for c in CASES])]
    check_freeze()
    assert len(results)==11
    save_new('service-memory-receipt-v1.json',dict(schema='Theory367ActualServiceMemoryControls-v1',
        freeze=pin(OUT/'service-memory-freeze-v1.json'),cases=results,all_expected_controls_passed=True,
        authority='actual CURRENT367 direct native constructor baseline and process-scoped service/author memory seals; no Source-owner seal claim',
        Source_owners_constructed=0,actual_primitive_checker_calls=0,automatic_promotions=0,
        old366_backend_replayed=False,already_tested_parser_replacement_replayed=False,
        filesystem_mutation_tests_executed=False,all_child_processes_closed=True))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('prepare','run','child'))
    parser.add_argument('--case',choices=CASES)
    args=parser.parse_args()
    if args.action=='child':print(json.dumps(child(args.case),sort_keys=True),flush=True)
    else:globals()[args.action]()
