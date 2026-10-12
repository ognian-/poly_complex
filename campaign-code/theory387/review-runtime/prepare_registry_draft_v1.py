"""Propose contracts only; neither admission nor current registry mutation."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def validpin(p):assert p==pin(p['path']),p['path']
def write(name,x):(D/name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
base=read('atlas-deltas/theory386/checked-source-services-v1.json');rows=[]
rows.extend(copy.deepcopy(read('campaign-code/theory387/root/metric-service-proposals-v1.json')['services']))
rows[0]['input_schema']='ExactMetricPointsInput-v1';rows[0]['hostile_example']=pin('campaign-code/theory387/root/metric-service-examples/hostile-indefinite-metric-v1.json') if (R/'campaign-code/theory387/root/metric-service-examples/hostile-indefinite-metric-v1.json').exists() else pin('campaign-code/theory387/root/metric-service-examples/hostile-indefinite-v1.json')
dist=copy.deepcopy(rows[0]);dist.update(id='t387-exact-distance-profile',name='Exact Euclidean squared-distance Cayley-Menger profile',input_schema='ExactSquaredDistancesInput-v1',command='python3 apoly/checked_source_service_qualified.py execute t387-exact-distance-profile --input PATH.json')
for role,inp in [('positive',dict(schema='ExactSquaredDistancesInput-v1',squared_distances=[[0,1,4],[1,0,5],[4,5,0]],simplices=[[0,1,2]])),('changed',dict(schema='ExactSquaredDistancesInput-v1',squared_distances=[[0,4,16],[4,0,20],[16,20,0]],simplices=[[0,1,2]]))]:
 p=D/'fixtures'/f'distance-{role}-v1.json';p.write_text(json.dumps(inp,sort_keys=True)+'\n');dist[role+'_example']=pin(str(p.relative_to(R)))
dist['hostile_example']=pin('campaign-code/theory387/root/metric-service-examples/hostile-non-euclidean-v1.json');rows.append(dist)
rows.append(copy.deepcopy(read('campaign-code/theory387/root/metric-composition-proposal-v1.json')['service']))
rows.append(copy.deepcopy(read('campaign-code/theory387/root/cm11-metric-service-proposal-v1.json')['service']))
launch=[pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
rows.append(dict(id='t387-nonreduced-series',name='Exact implicit series over F4 epsilon quotient',input_schema='Theory387NonreducedSeriesInput-v1',output_schema='Theory387NonreducedSeriesResult-v1',implementation=pin('campaign-code/theory387/review-runtime/nonreduced_service_adapter_v1.py'),dependencies=launch+[pin('campaign-code/theory387/review-geometry/nonreduced_series_v2.py')],evidence=[pin('campaign-code/theory387/review-geometry/review-v1.json'),pin('campaign-code/theory387/geometry/derivations-v1.md')],positive_example=pin('campaign-code/theory387/geometry/nonreduced-positive-input-v1.json'),changed_example=pin('campaign-code/theory387/review-geometry/service-fresh-input-v1.json'),hostile_example=pin('campaign-code/theory387/review-geometry/service-critical-input-v1.json'),environment='sage',arguments=['--input','{input}'],max_input_bytes=10000,timeout_seconds=60,source_mechanisms=['F4 epsilon nonreduced implicit-series receiver'],guards=['Literal nilpotency2..5 and order1..40; forcing address distinct and coefficient codes0..3.','Nonunit derivative at constant1 rejects; no crystalline identification or native EML operation.'],native_source_port=False,native_composable=False,automatic_promotions=0,capability='checked-instance',command='python3 apoly/checked_source_service_qualified.py execute t387-nonreduced-series --input PATH.json'))
contracts=read('campaign-code/theory387/analytic/callable-contracts-v1.json')['contracts'];deps={x['service']:x for x in read('campaign-code/theory387/review-analytic/dependency-closure-v1.json')['services']}
for c in contracts:
 suffix=c['id'].removeprefix('t387-separately-callable-');prefix='campaign-code/theory387/review-analytic/runtime-examples/'
 changed=prefix+suffix+'-changed-input.json'
 if suffix in ('cir','entropy'):changed=prefix+suffix+'-changed-input-v2.json'
 files=deps[c['id']]['files'];impl=pin('campaign-code/theory387/review-analytic/checked_analytic_service_v1.py')
 files=[p for p in files if p['path']!=impl['path']]+launch
 row=dict(id=c['id'],name='Reviewed '+suffix+' bounded receiver',input_schema=c['input_sort'],output_schema='Theory387ReviewedAnalyticServiceResult-v1',implementation=impl,arguments=['--service',c['id'],'--input','{input}'],environment='sage',environment_requirements=[],dependencies=files,evidence=[pin('campaign-code/theory387/analytic/primary-proofs-v1.md'),pin('campaign-code/theory387/analytic/callable-contracts-v1.json'),pin('campaign-code/theory387/review-analytic/dependency-closure-v1.json')],positive_example=c['input_example'],changed_example=pin(changed),hostile_example=pin(prefix+suffix+'-hostile-input.json'),max_input_bytes=4000000,timeout_seconds=300,source_mechanisms=['Theory387 literal analytic contract '+suffix],guards=[c['strict_guards'],c['public_limitation'],'Checked invocation preserves unresolved, partial, rejection and bounded search meanings. It does not imply the requested mathematical construction succeeds.'],native_source_port=False,native_composable=False,automatic_promotions=0,capability='checked-instance',command='python3 apoly/checked_source_service_qualified.py execute '+c['id']+' --input PATH.json')
 if suffix=='crossline':row['changed_example_qualification']='Frozen-receiver repeat; changed phase or eta rejects. No parametric geometric family supplied.'
 rows.append(row)
for row in rows:
 row['authority']='PROPOSED reviewed finite checked-instance contract; root admission remains required.'
 row['dependencies']=list({p['path']:p for p in row['dependencies']}.values())
 for p in [row['implementation'],*row['dependencies'],*row['evidence'],row['positive_example'],row['changed_example'],row['hostile_example']]:validpin(p)
registry=copy.deepcopy(base);registry.update(schema='CheckedSourceServiceRegistry-v2',previous_registry=pin('atlas-deltas/theory386/checked-source-services-v1.json'),inherited_services=len(base['services']),new_services=len(rows),services=base['services']+rows)
assert registry['services'][:len(base['services'])]==base['services'];assert len(set(x['id']for x in registry['services']))==len(registry['services'])
write('proposed-checked-service-registry-v1.json',registry)
write('registry-proposal-metadata-v1.json',dict(schema='Theory387ProposedServiceRegistry-v1',status='PROPOSED-NOT-ADMITTED',registry=pin('campaign-code/theory387/review-runtime/proposed-checked-service-registry-v1.json'),inherited_service_prefix_exact=True,inherited_services=len(base['services']),new_services=len(rows),total_services=len(registry['services']),new_service_ids=[r['id']for r in rows],root_adjudicated=False,automatic_promotions=0,receiver_qualification_policy='Exact inherited V2 receiver-qualification pin and required IDs retained; root alone may append current corrections.',recursive_dependency_policy='All actual repository implementation, import, runpy and source-data dependencies pinned; environment packages are explicit environmental requirements.',native_rules_added=0,native_interfaces_added=0))
print(json.dumps(dict(status='PROPOSED-NOT-ADMITTED',new_services=len(rows),total_services=len(registry['services']))))
