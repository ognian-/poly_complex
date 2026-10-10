"""No-query annex inventory, static boundary and synthetic predicate controls."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import ast
import json
import runpy

OWN=Path(__file__).resolve().parent
R=runpy.run_path(str(OWN/'late-metadata-annex-v4.py'))
C=R['C'];require=R['require'];checks=[]
goals,descriptor,admission,requests=R['inventory']()
require(len(requests)==19 and sum(r['kind']=='late-direction' for r in requests)==3 and
        sum(r['kind']=='late-binding' for r in requests)==16,'Wrong actual root19 inventory')
for row,expected in zip(requests,goals['requests']):
    require(all(row[k]==v for k,v in expected.items()),'Query mapping changed')
    obj=C['verify_record'](row['full_context'])
    require(set(obj['guards'])=={'coefficient','domain','branch','orientation','grading','variance','effectivity','functoriality','native_realization'},'Guard lost')
checks.append('Actual frozen root19 query/order/pointer/parent mappings and UTF8 full-record pointers/nine guards verified; no query execution')
code=(OWN/'late-metadata-annex-v4.py').read_text();tree=ast.parse(code)
imports=[(n.module if isinstance(n,ast.ImportFrom) else a.name) for n in ast.walk(tree)
         if isinstance(n,(ast.Import,ast.ImportFrom)) for a in ([None] if isinstance(n,ast.ImportFrom) else n.names)]
require(not any(n.startswith(('apoly','theory','Source','persistent')) for n in imports),'Repository owner/index import')
run=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run')
calls=[n for n in ast.walk(run) if isinstance(n,ast.Call)]
gate=min(n.lineno for n in calls if isinstance(n.func,ast.Name) and n.func.id=='actual_gates')
activation=min(n.lineno for n in calls if isinstance(n.func,ast.Subscript) and isinstance(n.func.slice,ast.Constant) and n.func.slice.value=='activate_public_metadata')
sqlite=min(n.lineno for n in ast.walk(run) if isinstance(n,ast.Import) and any(a.name=='sqlite3' for a in n.names))
require(gate<sqlite<activation,'Actual gates must precede SQLite/AST activation')
seal_calls=[n for n in calls if isinstance(n.func,ast.Subscript) and isinstance(n.func.slice,ast.Constant) and n.func.slice.value=='seal']
require(len(seal_calls)==2 and "'?mode=ro&immutable=1'" in code and "'PRAGMA query_only=ON'" in code and
        "fcntl.LOCK_SH|fcntl.LOCK_NB" in code and "path.open('xb')" in code,'Read-only lease/two-seal/append-only boundary changed')
require('cache_build' not in code and 'install_plan' not in code and 'Source(' not in code,'Forbidden mutator')
require(not any((R['OUTPUT']/n).exists() for n in ['freeze.json','receipt.json','failure.json']),'Actual annex route occupied')
checks.append('Static no-repository-import/read-only cache/lease/append-only/two-seal boundary; actual373 gates precede activation; actual annex output remains unexecuted')

inputs={k:{'path':'SYNTHETIC/'+k,'bytes':1,'sha256':'0'*64} for k in
        ['configuration','publication','installed_search','closed_current_operator']}
watch=dict(schema='Theory368ActualPostpublicationMetadataReceipt-v1',status='PASS',automatic_promotions=0,
    total_request_count=373,completed_requests=373,request_count=373,original_request_count=293,root_scientific_request_count=44,
    additional_request_count=36,supplement_bound_parent_query_count=32,requests=[{'request_id':'SYNTHETIC-'+str(i)} for i in range(373)],
    pending_request_ids=[],unexpected_error_branches=[],uncaptured_branches=0,failure=None,complete_index_hashes_run=2,
    initial_complete_index_digest='SYNTHETIC-UTF8',final_complete_index_digest='SYNTHETIC-UTF8',
    all_referenced_context_pins_reverified=True,referenced_context_pin_checks_at_end=7,referenced_context_pin_count=7,
    standalone_public_metadata_query_calls=373,standalone_public_metadata_query_returns=373,
    full_Source_calls=0,native_checker_calls=0,native_constructor_calls=0,
    configuration=inputs['configuration'],publication=inputs['publication'],installed_search=inputs['installed_search'],
    prior_closed_current_operator=inputs['closed_current_operator'])
R['check_prior_watch'](watch,inputs,'SYNTHETIC-UTF8')
for label,change in [
    ('incomplete373',lambda o:o.update(completed_requests=372)),
    ('failed373',lambda o:o.update(status='FAIL')),
    ('differentUTF8finalseal',lambda o:o.update(final_complete_index_digest='SYNTHETIC-different')),
    ('pending373request',lambda o:o.update(pending_request_ids=['SYNTHETIC-pending'])),
    ('unverifiedendpins',lambda o:o.update(all_referenced_context_pins_reverified=False)),
    ('Sourcecallclaim',lambda o:o.update(full_Source_calls=1)),
    ('changedpublication',lambda o:o.update(publication={'path':'SYNTHETIC/wrong'}))]:
    changed=deepcopy(watch);change(changed)
    try:R['check_prior_watch'](changed,inputs,'SYNTHETIC-UTF8')
    except ValueError:checks.append('Rejected synthetic prior-watch predicate: '+label)
    else:raise AssertionError('Forbidden373 fixture accepted: '+label)

#Isolate only snapshot function, with an explicitly invented pin namespace.
#This tests truthful partial counters, not an actual runtime/owner/native proof.
snapshot=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='context_pins')
fixture_pin=lambda path:dict(path=str(path),bytes=1,sha256='0'*64)
seen=[]
def verify_fixture(ref):
    if len(seen)==2:raise ValueError('SYNTHETIC third pin changed')
    seen.append(ref['path'])
ns=dict(Path=Path,deepcopy=deepcopy,require=require,pin=fixture_pin,pinned=lambda ref:({'ready':fixture_pin('SYNTHETIC/prior-ready')} if ref['path']=='SYNTHETIC/prior-freeze' else {'inventory':fixture_pin('SYNTHETIC/prior-inventory')} if ref['path']=='SYNTHETIC/prior-plan' else {}),verify=verify_fixture)
exec(compile(ast.Module(body=[snapshot],type_ignores=[]),'isolated-synthetic-pin-counter','exec'),ns)
progress=dict(required=[],start_checks=0)
try:ns['context_pins']('SYNTHETIC/ready.json',{}, {}, {}, {},inputs,{'plan':fixture_pin('SYNTHETIC/prior-plan'),'freeze':fixture_pin('SYNTHETIC/prior-freeze')},[],progress)
except ValueError:pass
else:raise AssertionError('Synthetic third pin should fail')
require(progress['start_checks']==len(seen)==2 and len(progress['required'])>=3,'Partial physical pin counts false')
checks.append('Synthetic isolated snapshot failure records exactly2 completed entry pin checks; no actual metadata/runtime activation')


#Failure-only execution of the isolated function in an invented engineering
#namespace: no files, actual ready seal, public AST, SQLite or query activation.
import io
import time
from contextlib import redirect_stdout
captured={}
def fake_write(route,value):
    captured[route]=deepcopy(value);return fixture_pin('SYNTHETIC/'+route)
def missing_gate(*args):raise KeyError('SYNTHETIC missing actual373 receipt')
fake=dict(basic_ready=lambda path:{},inventory=lambda:(goals,descriptor,admission,requests),
    output_write=fake_write,pin=fixture_pin,EXPECTED=Path('SYNTHETIC/goals'),
    C={'now':lambda:'SYNTHETIC-time'},actual_gates=missing_gate,time=time)
exec(compile(ast.Module(body=[run],type_ignores=[]),'isolated-synthetic-failure-receipt','exec'),fake)
with redirect_stdout(io.StringIO()):rc=fake['run']('SYNTHETIC/ready')
failed=captured['failure.json']
require(rc==1 and failed['status']=='FAIL' and failed['prior373'] is None and
        failed['request_count']==failed['complete_index_hashes_run']==failed['standalone_public_metadata_query_calls']==0 and
        failed['failed_batch_checkpoint_permanent'] is True and len(failed['pending_request_ids'])==19,
        'Malformed gated attempt must retain permanent truthful zero-query failure')
checks.append('Synthetic failure-only isolated run preserves permanent zero-query/zero-seal19-pending receipt despite missing ready actual373 field; no actual runtime/file activation')


#Exact prior inventory/hash/order predicates use invented373 records; the
#positive fixture is engineering data, never an actual completed watch.
fake_ready={k:fixture_pin('SYNTHETIC/'+k) for k in ['current_watch_inputs','public_definition_spec','family_map']}
fake_ready['canonical_data_pins']=[]
fake_requests=[{'request_id':'SYNTHETIC-exact-'+str(i),'query':'SYNTHETIC question '+str(i)} for i in range(373)]
fake_watch=deepcopy(watch);fake_watch['plan']=fixture_pin('SYNTHETIC/prior-plan')
fake_watch['requests']=[dict(request_id=r['request_id'],frozen_request_sha256=C['digest'](r)) for r in fake_requests]
fake_inventory=dict(schema='Theory368PostpublicationMetadataQuestionInventory-v1',automatic_promotions=0,
    planned_total_request_count=373,original_request_count=293,root_scientific_request_count=44,additional_request_count=36,requests=fake_requests)
fake_plan=dict(schema='Theory368PostpublicationMetadataExecutionPlan-v1',automatic_promotions=0,total_request_count=373,
    query_limit=373,display_cap=4,native_checker_budget=0,actual_inputs=fake_ready['current_watch_inputs'],
    public_definition_spec=fake_ready['public_definition_spec'],family_map=fake_ready['family_map'],canonical_data_pins=[],
    inventory=fixture_pin('SYNTHETIC/prior-inventory'),code_pins=[C['pin'](goals['prior_watcher'])])
fake_freeze=dict(schema='Theory368PostpublicationMetadataFreeze-v1',automatic_promotions=0,plan=fake_watch['plan'],
    inventory=fake_plan['inventory'],planned_query_count=373,configuration=inputs['configuration'],publication=inputs['publication'])
fake_prior_ready=dict(schema='Theory368PostpublicationMetadataReady-v1',authorized_by='/root',automatic_promotions=0,
    plan=fake_watch['plan'],runner=C['pin'](goals['prior_watcher']),root_reviewed=True,exact_function_AST_closure_reviewed=True,
    current_closed_owner_and_cache_witnesses_reviewed=True,arm_execution_authorized=True)
args=[fake_watch,fake_plan,fake_inventory,fake_freeze,fake_prior_ready,inputs,fake_ready,goals]
R['check_prior_provenance'](*args)
for label,change in [
    ('wrong373captureorder',lambda a:a[0]['requests'].reverse()),
    ('wrongfrozenrequesthash',lambda a:a[0]['requests'][0].update(frozen_request_sha256='SYNTHETIC wrong')),
    ('wrong373planAST',lambda a:a[1].update(public_definition_spec=fixture_pin('SYNTHETIC/wrong'))),
    ('wrong373freezeinventory',lambda a:a[3].update(inventory=fixture_pin('SYNTHETIC/wrong'))),
    ('unroot373executionseal',lambda a:a[4].update(authorized_by='other'))]:
    changed=deepcopy(args);change(changed)
    try:R['check_prior_provenance'](*changed)
    except ValueError:checks.append('Rejected synthetic exact373 provenance: '+label)
    else:raise AssertionError('Forbidden exact373 fixture accepted: '+label)

result=dict(schema='Theory368LateMetadataAnnexEngineeringReceipt-v3',status='PASS-inactive-static-and-synthetic-controls-only',
    expected=C['pin'](R['EXPECTED']),runner=C['pin'](OWN/'late-metadata-annex-v4.py'),
    inactive_package=C['pin'](OWN/'late-metadata-annex-inactive-v4.json'),engineering_test=C['pin'](__file__),
    common=C['pin'](OWN/'current-watch-draft-common-v3.py'),existing373_runner=C['pin'](OWN/'current-watch-draft-run-v4.py'),
    checks=checks,check_groups=len(checks),query_count=19,direction_count=3,parent_bindings=16,
    actual_metadata_queries=0,actual_public_AST_activation=0,actual_SQLite_connections=0,
    actual_Source_instances=0,existing373_files_edited=0,automatic_promotions=0,
    actual373_receipt_supplied=False,actual_closed_operator_supplied=False,actual_root_annex_seal_supplied=False)
p=OWN/'late-metadata-annex-engineering-receipt-v3.json'
with p.open('xb') as stream:stream.write(json.dumps(result,sort_keys=True,indent=2).encode()+b'\n')
print(json.dumps(dict(status=result['status'],receipt=C['pin'](p),check_groups=len(checks))))
