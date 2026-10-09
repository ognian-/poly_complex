"""Actual successor operator controls. Independent fixtures; no old366 replay.

All result/hostile paths are prepared before starting any live subprocess.
Run only after root installs/reviews actual successor files and manifests.
"""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
EXAMPLES=HERE/'examples'


def pin(path):
    path=Path(path);path=path if path.is_absolute() else ROOT/path
    raw=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def read(path): return json.loads(Path(path).read_text())
def save(path,value): Path(path).write_text(json.dumps(value,sort_keys=True,indent=2)+'\n')
def exact(left,right): return json.dumps(left,sort_keys=True,separators=(',',':'))==json.dumps(right,sort_keys=True,separators=(',',':'))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--entrypoint',required=True);parser.add_argument('--backend',required=True)
    parser.add_argument('--config',required=True);parser.add_argument('--output-child',required=True)
    args=parser.parse_args()
    if args.backend!='theory367_live_search_current':raise ValueError('actual changed367 backend only; old366 replay forbidden')
    out=HERE/args.output_child
    if out.parent!=HERE or not args.output_child or out.exists():raise ValueError('fresh bounded output child required')
    out.mkdir()
    cases=[];paths=set()
    def case(name,inputs,request,goal,kind,expected=None,budget=1,omit_goal=False,execute=True):
        base=['./campaign-code/theory361/run-python.sh',args.entrypoint,'--config',args.config,'native',
              '--request',str(Path(request).relative_to(ROOT)),'--given',str(Path(inputs).relative_to(ROOT))]
        if execute:
            base+=['--execute','--reviewer','Theory367 independent finite operator reconstruction',
                   '--evidence','separately reconstructed literal operands, complete expected result, fixed independent live AST',
                   '--checker-budget',str(budget)]
            if not omit_goal:base+=['--goal',str(Path(goal).relative_to(ROOT))]
        cases.append(dict(id=name,argv=base,kind=kind,expected=expected))
        paths.update((str(Path(inputs).relative_to(ROOT)),str(Path(request).relative_to(ROOT))))
        if goal:paths.add(str(Path(goal).relative_to(ROOT)))
    # Every367literal positive, including two non-trial high-r controls.
    for inputs in sorted(EXAMPLES.glob('t367-*-inputs.json')):
        name=inputs.name.removesuffix('-inputs.json');request=EXAMPLES/(name+'-request.json');goal=EXAMPLES/(name+'-live-goal.json')
        expected=EXAMPLES/(name+'-independent-result.json')
        paths.add(str(expected.relative_to(ROOT)))
        case(name,inputs,request,goal,'positive367',str(expected.relative_to(ROOT)))
    # Changed engine compatibility: all inherited services touched by composition.
    for name in ('sampling','metric','variational'):
        inputs=ROOT/'campaign-code/theory365/runtime-prep/examples'/('t365-'+name+'-inputs.json')
        request=inputs.with_name('t365-'+name+'-request.json')
        goal=ROOT/'campaign-code/theory365/root/cli/operator-goals-v2'/('t365-'+name+'-live-goal.json')
        expected=out/('independent-inherited-'+name+'-result.json')
        save(expected,read(inputs)[0]['value']['expected_goal'])
        # Inherited expected arithmetic was independently frozen by365. Copying
        # that literal fixture is compatibility, not a new mathematical proof.
        case('inherited365-'+name,inputs,request,goal,'positive365',str(expected.relative_to(ROOT)))
        paths.add(str(expected.relative_to(ROOT)))
    selected='t367-nygaard';inputs=EXAMPLES/(selected+'-inputs.json');request=EXAMPLES/(selected+'-request.json');goal=EXAMPLES/(selected+'-live-goal.json')
    case('planning-default',inputs,request,goal,'planning',execute=False)
    case('zero-checker-budget',inputs,request,goal,'global-budget',budget=0)
    case('missing-independent-live-goal',inputs,request,goal,'cli-rejected',omit_goal=True)
    wrong_goal=read(goal);wrong_goal['label']='independently wrong interface label'
    wrong_path=out/'wrong-live-goal.json';save(wrong_path,wrong_goal)
    case('wrong-independent-live-goal',inputs,request,wrong_path,'cli-rejected')
    mutations=[
        ('nygaard-bool-prime','nygaard',lambda v:v['packet'].update(p=True),'guard'),
        ('nygaard-float-prime','nygaard',lambda v:v['packet'].update(p=2.0),'guard'),
        ('nygaard-composite-prime','nygaard',lambda v:v['packet'].update(p=4),'guard'),
        ('nygaard-output-bit-budget-before-pow','nygaard',lambda v:v['packet'].update(p=97,r=24,s=12),'local-budget'),
        ('expected-bool-zero-alias','nygaard',lambda v:v['expected_goal'].update(automatic_promotions=False),'guard'),
        ('moment-bool-orientation','moment',lambda v:v['packet'].update(orientation=True),'guard'),
        ('moment-missing-complement-choice','moment',lambda v:v['packet']['parameters'][2].pop(),'guard'),
        ('moment-expected-true-one-alias','moment',lambda v:v['expected_goal'].update(cohomology_pullback_injective=1),'guard'),
        ('source-card-cast','moment',lambda v:v['packet'].update(source_card_cast=True),'guard'),
        ('clock-unknown-branch-producer','clock-normal_order_bound-anchored',lambda v:v['packet'].update(branch_producer='source_recipe'),'guard'),
        ('clock-crossed-branch-producer','clock-normal_order_bound-anchored',lambda v:v['packet'].update(branch='uniform'),'guard'),
        ('clock-Gamma-event-mass-floor','clock-normal_order_bound-anchored',lambda v:v['packet'].update(selection_scope='Gamma-event-mass'),'guard'),
        ('clock-zero-global-floor','clock-normal_order_bound-anchored',lambda v:v['packet'].update(weight_min='0'),'guard'),
        ('clock-critical-full-graph','clock-cosine_nonlumpability',lambda v:v['packet'].update(r='1/3'),'guard'),
        ('clock-trial-only-variance-failure','clock-invariant_ceiling',lambda v:v['packet'].update(r='1/4'),'guard'),
        ('history-missing-independent-initial','reachability',lambda v:v['packet'].pop('expected_initial'),'guard'),
        ('history-wrong-independent-initial','reachability',lambda v:v['packet'].update(expected_initial=v['packet']['point']),'guard'),
        ('history-raw-float','reachability',lambda v:v['packet']['point'].__setitem__(0,0.25),'guard'),
        ('history-raw-bool','reachability',lambda v:v['packet']['point'].__setitem__(0,True),'guard'),
        ('history-raw-text-cap-before-Fraction','reachability',lambda v:v['packet']['point'].__setitem__(0,'9'*4097),'guard'),
        ('history-zero-work-budget','reachability',lambda v:v['packet']['budgets'].update(work_steps=0),'guard'),
        ('history-bool-work-budget','reachability',lambda v:v['packet']['budgets'].update(work_steps=True),'guard'),
        ('history-enlarged-work-budget','reachability',lambda v:v['packet']['budgets'].update(work_steps=257),'guard'),
        ('history-micro-budget-stop','reachability',lambda v:v['packet']['budgets'].update(microsteps=1),'local-budget'),
    ]
    for name,fixture,mutate,kind in mutations:
        value=read(EXAMPLES/('t367-'+fixture+'-inputs.json'));mutate(value[0]['value'])
        hostile=out/(name+'-inputs.json');save(hostile,value)
        case(name,hostile,EXAMPLES/('t367-'+fixture+'-request.json'),EXAMPLES/('t367-'+fixture+'-live-goal.json'),kind)
    for item in cases:
        (out/(item['id']+'.stdout.json')).touch();(out/(item['id']+'.stderr.txt')).touch()
    (out/'receipt.json').touch()
    paths.update((args.entrypoint,args.config,'apoly/'+args.backend+'.py',
                  'apoly/theory367_ports.py','apoly/theory367_services.py','apoly/theory367_interfaces.py',
                  'apoly/theory261_search.py','apoly/theory261_live_search.py'))
    frozen=dict(schema='Theory367IndependentOperatorControlFreeze-v1',automatic_promotions=0,
        old366_backend_replayed=False,pins=[pin(path) for path in sorted(paths)],cases=cases)
    save(out/'freeze.json',frozen)
    receipts=[]
    for item in cases:
        for ref in frozen['pins']:assert pin(ref['path'])==ref,'changed frozen input'
        started=time.monotonic();completed=subprocess.run(item['argv'],cwd=ROOT,text=True,capture_output=True,timeout=600)
        stdout=out/(item['id']+'.stdout.json');stderr=out/(item['id']+'.stderr.txt')
        stdout.write_text(completed.stdout);stderr.write_text(completed.stderr)
        receipt=dict(id=item['id'],returncode=completed.returncode,wall_seconds=round(time.monotonic()-started,6),
                     stdout=pin(stdout),stderr=pin(stderr))
        if item['kind']=='cli-rejected':
            assert completed.returncode==2,completed.stderr
            error=json.loads(completed.stderr.strip().splitlines()[-1]);assert error['status']=='rejected',error
            receipt.update(native_checker_calls=0,certificate=False,reason=error['reason'])
        else:
            assert completed.returncode==0,completed.stderr
            result=json.loads(completed.stdout);assert result['backend']==args.backend
            assert result['automatic_promotions']==0 and result['atlas_mutated'] is False
            payload=result['result']
            if item['kind']=='planning':
                assert payload['mode']=='planning-only' and 'result' not in payload
                receipt.update(native_checker_calls=0,certificate=False)
            else:
                execution=payload['result']
                if item['kind'].startswith('positive'):
                    assert execution['status']=='constructed' and execution['checker_calls']==1
                    field='computation' if item['kind']=='positive367' else 'arithmetic'
                    actual=execution['result']['analysis']['result']
                    assert exact(actual[field],read(ROOT/item['expected']))
                    assert actual['analytic_proofs_executed'] is False
                    receipt.update(native_checker_calls=1,certificate=True,complete_type_sensitive_expected_equality=True)
                else:
                    assert execution['certificate'] is None and execution['result'] is None
                    calls=0 if item['kind']=='global-budget' else 1
                    assert execution['checker_calls']==calls,execution
                    status='budget-stop' if item['kind'] in ('global-budget','local-budget') else 'rejected'
                    observed=execution['status'] if status=='budget-stop' else execution['events'][0]['result']['status']
                    assert observed==status,execution
                    receipt.update(native_checker_calls=calls,certificate=False,declared_outcome=status)
        receipts.append(receipt);print(json.dumps(receipt,sort_keys=True),flush=True)
    for ref in frozen['pins']:assert pin(ref['path'])==ref,'changed frozen input'
    save(out/'receipt.json',dict(schema='Theory367IndependentOperatorControls-v1',freeze=pin(out/'freeze.json'),
        cases=receipts,all_expected_controls_passed=True,automatic_promotions=0,
        authority='bounded supplied-input arithmetic, typing, resource, branch and CLI compatibility controls only',
        analytic_geometric_or_universal_proofs_verified=False,old366_backend_replayed=False))


if __name__=='__main__':main()
