"""Fresh changed-boundary checks of the actual nested ObjectRegistry/SearchEngine."""
from runtime_common_v1 import *
import copy, importlib.util, sys

sys.path.insert(0, str(ROOT/'campaign-code/theory385/analytic'))
spec=importlib.util.spec_from_file_location('runtime_review_stein',ROOT/'campaign-code/theory385/analytic/stein_native_draft_v1.py')
module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
from theory261_search import ObjectRegistry, SearchEngine, GoalBinding, step, ref

supplied=read('campaign-code/theory385/analytic/stein-positive-input-v1.json')
supplied['source']['feature_count']=6
source=module.source_call([supplied['source']]); assert source['status']=='constructed'
tests=[]
try:
    ObjectRegistry([dict(id='injected',type='RetainedOriginalU2ThorinPair385',value=source['value'])],extra_raw_types=module.RAW_TYPES)
except Exception as error:
    tests.append(dict(test='raw-intermediate-injection',rejected=True,reason=str(error)))
else:raise AssertionError('Intermediate injection accepted')
edited=copy.deepcopy(source['value']); edited['producer']['left_history'].append('invented-history')
result=module.observer_call([edited]); assert result['status']=='rejected'
tests.append(dict(test='stale-history-digest',result=result))
for label,mutate in [
    ('shared-family',lambda d:d.update(right_family=d['left_family'])),
    ('physical-certification',lambda d:d.update(physical_source_claim='physical-independent-certification')),
    ('structured-producer',lambda d:d['producer'].update(schema='UnsuppliedProducer-v1')),
    ('changed-observer-role',lambda d:d['producer'].update(observers=['2'])),
    ('boolean-feature-count',lambda d:d.update(feature_count=True))]:
    altered=copy.deepcopy(supplied['source']); mutate(altered)
    result=module.source_call([altered]); assert result['status']=='rejected'
    assert type(result['value']['reason']) is str
    tests.append(dict(test=label,result=result))
engine=SearchEngine(ObjectRegistry([dict(id='source',type='DeclaredTwoLegProductBits385',value=supplied['source'])],extra_raw_types=module.RAW_TYPES),extra_rules=module.RULES,extra_interfaces=module.INTERFACES)
goal=GoalBinding('GrowingBoundedOriginalSteinKernel385',(step(module.RULES[1].name,step(module.RULES[0].name,ref('source'))),),('constructed',),'fresh independent one-checker boundary')
partial=engine.search(goal,reviewer='fresh independent runtime reviewer',evidence='bounded receiver integrity controls',checker_budget=1,max_steps=2,max_nodes=8,max_candidates=1)
assert partial['status']=='budget-stop' and partial['checker_calls']==1 and len(partial['partial_constructions'])==1
assert partial['certificate'] is None
write(HERE/'nested-stein-one-checker-v1.json',dict(schema='Theory385NestedSteinPartial-v1',supplied_input=supplied,search=partial,automatic_promotions=0))
tests.append(dict(test='one-checker-budget',status=partial['status'],checker_calls=1,retained_partial_count=1,certificate=None))
write(HERE/'nested-stein-boundary-v1.json',dict(schema='Theory385NestedSteinRuntimeBoundary-v1',status='PASS',checks=tests,
    implementation=pin('campaign-code/theory385/analytic/stein_native_draft_v1.py'),one_checker_trace=pin(HERE/'nested-stein-one-checker-v1.json'),
    actual_runtime='ObjectRegistry and SearchEngine; explicit nested AST, two additional rules and one interface local to the service',
    source_premise='Named disjoint families under an external product-fair-bit law; identifier syntax does not establish physical independence',
    integrity_boundary='retained_digest is an integrity check, not a signature. Trusted typed producer execution supplies the intermediate provenance',
    dependency_boundary='Nested run() supplies only its own implementation pin. This check is candidate-local. Root-admitted outer load must independently verify all 532 dependency entries.',
    global_native_rules_added=0,global_native_interfaces_added=0,automatic_promotions=0))
print(json.dumps(dict(status='PASS',controls=len(tests),nested_checker_budget=1)))
