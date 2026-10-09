"""No Source instances, activation, global edits or old mathematical replay."""
import ast
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE/'apoly'), str(ROOT/'apoly')]
import theory365_ports as ports
import theory365_interfaces as interfaces
import theory365_services as services
import theory365_search_extension as extension


def rejection(label, fn):
    try:
        fn()
    except ValueError as exc:
        return dict(label=label, status='guard-rejected', reason=str(exc))
    raise AssertionError('hostile accepted: '+label)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt-version',default='v2')
    args=parser.parse_args()
    if not args.receipt_version.startswith('v') or not args.receipt_version[1:].isdigit():
        raise ValueError('literal receipt version required')
    target=HERE/('static-controls-'+args.receipt_version+'.json')
    if target.exists():
        raise ValueError('static receipt exists; choose a fresh version instead of overwriting')
    positive=[]
    hostile=[]
    examples={}
    for fixture in ('sampling', 'sampling-two', 'metric', 'metric-complex', 'variational'):
        family={'sampling':'marked_sampling', 'metric':'graph_metric', 'variational':'variational_arguments'}[fixture.split('-')[0]]
        value=json.loads((HERE/'examples'/('t365-'+fixture+'-inputs.json')).read_text())[0]['value']
        result=ports.receive(family, value)
        assert result['arithmetic'] == value['expected_goal']
        assert type(result['automatic_promotions']) is int and result['automatic_promotions'] == 0
        assert result['analytic_proofs_executed'] is False and result['original_poly_cast'] is False
        positive.append(dict(fixture=fixture, family=family, output_sort=result['output_sort'], status='constructed'))
        examples.setdefault(family, value)
    for family,value in examples.items():
        for key in ('input_sort','packet','expected_goal'):
            bad=deepcopy(value); del bad[key]
            hostile.append(rejection(family+' omitted '+key, lambda b=bad,f=family: ports.receive(f,b)))
        for replacement in ('SourceCard', 'WrongInputSort', False):
            bad=deepcopy(value); bad['input_sort']=replacement
            hostile.append(rejection(family+' bad input sort '+str(replacement), lambda b=bad,f=family: ports.receive(f,b)))
        for key,replacement in (('coefficient','R'),('clock','unaddressed formula'),('source_card_cast',True)):
            bad=deepcopy(value); bad['packet'][key]=replacement
            hostile.append(rejection(family+' changed '+key, lambda b=bad,f=family: ports.receive(f,b)))
        bad=deepcopy(value); bad['packet']['source_card']={'input_sort':'SourceCard'}
        hostile.append(rejection(family+' added SourceCard', lambda b=bad,f=family: ports.receive(f,b)))
        bad=deepcopy(value); bad['expected_goal']['extra']='invented result'
        hostile.append(rejection(family+' wrong independent goal', lambda b=bad,f=family: ports.receive(f,b)))
        numeric={'marked_sampling':'alpha','graph_metric':'epsilon_cubed','variational_arguments':'q'}[family]
        for replacement in (True,False,0.125,'1/0'):
            bad=deepcopy(value); bad['packet'][numeric]=replacement
            hostile.append(rejection(family+' bad scalar '+str(replacement), lambda b=bad,f=family: ports.receive(f,b)))
        bad=deepcopy(value); bad['expected_goal']['automatic_promotions']=False
        hostile.append(rejection(family+' bool in goal', lambda b=bad,f=family: ports.receive(f,b)))
    special=(
        ('marked_sampling','alpha','0'), ('marked_sampling','g','0'),
        ('marked_sampling','v',['1/2']*65),
        ('marked_sampling','v',['1']), ('marked_sampling','x',['0']),
        ('marked_sampling','state','SourceCard'), ('marked_sampling','orientation','negative'),
        ('marked_sampling','variance','pullback'), ('graph_metric','epsilon_cubed','1/3'),
        ('graph_metric','phase', [['1','0'],['1','0'],['1','1']]),
        ('graph_metric','phase_convention','principal logarithm without lift'),
        ('graph_metric','theta_lift',[0,1,3]), ('graph_metric','theta_lift',[0,True,2]),
        ('graph_metric','cover_sheet',True), ('variational_arguments','epsilon_cubed','0'),
        ('variational_arguments','q','0'),
        ('variational_arguments','deck_marking','projective changed six-generator 6q walk'),
        ('variational_arguments','rate_convention','unqualified optimal entropy constant'),
    )
    for family,key,replacement in special:
        bad=deepcopy(examples[family]); bad['packet'][key]=replacement
        if family=='marked_sampling' and key=='v' and len(replacement)==65:
            bad['packet']['x']=['1']*65
        hostile.append(rejection(family+' hostile '+key+' '+str(replacement), lambda b=bad,f=family: ports.receive(f,b)))
    hostile.append(rejection('unactivated service', services.verify))
    hostile.append(rejection('unactivated nonzero extension', lambda: extension.verify_extension('missing', 'PENDING', 'missing')))
    assert len(interfaces.RULES)==len(interfaces.INTERFACES)==len(interfaces.RAW_TYPES)==3
    assert tuple((s[0],s[1],s[2]) for s in interfaces.SPECS)==extension.EXPECTED_PORTS
    for path in (HERE/'apoly').glob('*.py'):
        compile(path.read_text(), str(path), 'exec')
    backend=(HERE/'apoly/theory365_live_search_current.py').read_text()
    tree=ast.parse(backend)
    assert 'from theory362_live_search_current import AtlasObjectBoundSearch as Parent' in backend
    assert backend.index('super().__init__(given=(), use_catalogue=False') < backend.index('self.native = native_engine(') < backend.index('self._capture_runtime_contract()')
    assert 'previous_extension_pins(PREVIOUS_EXTENSION_PATH, PREVIOUS_BACKEND_PATH)' in backend
    assert "EXTENSION_SHA='PENDING'" in backend and "DEPENDENCY_SHA='PENDING'" in (HERE/'apoly/theory365_services.py').read_text()
    baseline=json.loads((ROOT/'campaign-code/theory365/review/runtime/static-native-runtime-routes-v1.json').read_text())
    previous=next(p for p in baseline['pins'] if p['path']=='apoly/continuation_search_extension.py')
    assert sha256((ROOT/previous['path']).read_bytes()).hexdigest()==previous['sha256']
    receipt=dict(schema='Theory365PreparedNativeArithmeticStaticControls-v1',
        status='PASS bounded static/adaptor checks; activation and actual engine checks pending',
        automatic_promotions=0, Source_backend_instances=0, global_mutations=0,
        positive=positive, hostile=hostile, positive_count=len(positive), hostile_count=len(hostile),
        planned_registry=dict(inherited_rules=420,inherited_interfaces=432,new_rules=3,new_interfaces=3,rules=423,interfaces=435),
        unchanged_advisory_extension=previous,
        limitations=['Actual installed service/dependency/native execution and current5 source checks require root activation.',
                      'No analytic probability, entropy, Stein, FoxH, original-poly or global-metric theorem is executed.'])
    with target.open('x') as stream: stream.write(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(dict(status=receipt['status'],positive=len(positive),hostile=len(hostile),Source_backend_instances=0)))


if __name__=='__main__': main()
