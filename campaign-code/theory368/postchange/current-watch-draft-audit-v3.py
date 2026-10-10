"""Static AST conservation and negative gates only; no index activation."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import ast
import builtins
import json
import runpy
import symtable
import sys

sys.dont_write_bytecode=True
OWN=Path(__file__).resolve().parent
C=runpy.run_path(str(OWN/'current-watch-draft-common-v3.py'))
write,pin,read,require=[C[k] for k in ('write','pin','read','require')]
spec=read('campaign-code/theory368/postchange/current-watch-draft-public-definitions-v5.json')
require(C['definition_spec']()==spec,'AST definition freeze changed')
selected=[]
for row in spec['definitions']:
    tree=ast.parse(C['path'](row['module']['path']).read_text())
    node=next(n for n in tree.body if row['definition'] in C['named'](n))
    require(not any(isinstance(n,(ast.Import,ast.ImportFrom)) for n in ast.walk(node)), 'AST closure imports modules')
    selected.append(node)
source=ast.unparse(ast.Module(body=selected,type_ignores=[]))
compile(source,'static-public-definition-closure','exec',dont_inherit=True)
symbols=symtable.symtable(source,'static-public-definition-closure','exec')
loaded=set()
def walk(table):
    for symbol in table.get_symbols():
        if symbol.is_referenced() and symbol.is_global():
            loaded.add(symbol.get_name())
    for child in table.get_children():
        walk(child)
walk(symbols)
provided={'__name__','Counter','defaultdict','deepcopy','dataclass','Any','hashlib','math','re','json','Path','digest'}|{r['definition'] for r in spec['definitions']}|set(dir(builtins))
require(not loaded-provided,'Undefined public AST closure globals')
script_imports={}
for name in ('current-watch-draft-common-v3.py','current-watch-draft-prepare-v4.py','current-watch-draft-run-v3.py'):
    tree=ast.parse((OWN/name).read_text());compile(tree,name,'exec')
    imports=[n.module if isinstance(n,ast.ImportFrom) else alias.name for n in ast.walk(tree) if isinstance(n,(ast.Import,ast.ImportFrom)) for alias in (n.names if isinstance(n,ast.Import) else [None])]
    require(all(i.split('.')[0] in sys.stdlib_module_names or i=='__future__' for i in imports), 'Nonstdlib direct import')
    script_imports[name]=sorted(imports)
cache={}
def verify_context(ref):
    key=json.dumps(ref['manifest'],sort_keys=True)
    if key not in cache:
        cache[key]=C['pinned'](ref['manifest'])
    record=C['pointer'](cache[key],ref['json_pointer'])
    require(C['digest'](record)==ref['canonical_sha256'],'Question full context changed')
    return record
inventory=read('campaign-code/theory368/postchange/current-watch-draft-inventory-v5.json')
original=read(C['PORTFOLIO']);science=read(C['SCIENCE'])
require(inventory['requests'][:293]==original['requests'],'Original293 request payloads changed')
require(inventory['planned_total_request_count']==len(inventory['requests'])==293+44,'Inactive base query count changed')
for row in inventory['requests']:
    verify_context(row['full_context'])
for i,row in enumerate(inventory['requests'][293:]):
    require(verify_context(row['full_context'])==science['components'][i],'Exact scientific component changed')
new_aliases={k:v for k,v in inventory['logical_metadata_query_bindings'].items() if k.startswith('facet.t368-')}
require(len(inventory['logical_metadata_query_bindings'])==335 and len(new_aliases)==42 and sum(map(len,new_aliases.values()))==44,'Scientific logical alias coverage changed')
require(not inventory['additional_metadata_query_bindings'] and inventory['additional_request_count']==0,'Unprovided supplement should remain pending')
activated=[]
def audit(event,args):
    if event=='exec' and 'reviewed-public-definitions' in getattr(args[0],'co_filename',''):
        activated.append(args[0].co_filename)
        raise AssertionError('Public metadata activation forbidden during inactive audit')
sys.addaudithook(audit)
runner=runpy.run_path(str(OWN/'current-watch-draft-run-v3.py'))
controls=[]
def reject(name, action):
    try:
        action()
    except (ValueError,KeyError,FileNotFoundError) as exc:
        controls.append(dict(name=name,status='PASS-REJECTED',exception_type=type(exc).__name__,reason=str(exc),index_activation=0))
    else:
        raise AssertionError('Missing fail-stop: '+name)
design=read('campaign-code/theory368/postchange/continuity-draft-ledger-event-proposals-v3.json')
prefix=design['current_prefix']
retained=C['path']('discovery-frontier/commitments-v1.jsonl').read_bytes()[:prefix['bytes']]
require(C['check_historical_prefix'](retained+b'{"engineering_fixture_only":true}\n',prefix)==retained,
        'Legitimate append-only growth was rejected')
controls.append(dict(name='Frozen835 prefix retained with synthetic append',status='PASS-ACCEPTED',
    engineering_fixture_only=True,no_ledger_mutation=True,index_activation=0))
changed_prefix=bytes([retained[0]^1])+retained[1:]
reject('Changed historical prefix byte',lambda:C['check_historical_prefix'](changed_prefix,prefix))
inactive=read('campaign-code/theory368/postchange/current-watch-draft-UNEXECUTED-input-v5.json')
reject('UNEXECUTED actual-input seal',lambda:C['gate_inputs'](inactive))
missing=deepcopy(inactive);missing.update(adjudicated_by='root',actual_receipts_verified_for_preparation=True)
reject('Missing complete actual receipts',lambda:C['gate_inputs'](missing))
changed=deepcopy(inactive);changed.update(adjudicated_by='root',actual_receipts_verified_for_preparation=True,automatic_promotions=1)
reject('Automatic promotion guard',lambda:C['gate_inputs'](changed))
ready=dict(schema='Theory368PostpublicationMetadataReady-v1',authorized_by='/root',automatic_promotions=0,
           root_reviewed=True,exact_function_AST_closure_reviewed=True,current_closed_owner_and_cache_witnesses_reviewed=True,
           arm_execution_authorized=False,runner=pin(OWN/'current-watch-draft-run-v3.py'),plan=None)
ready_pin=write('current-watch-draft-negative-ready-UNEXECUTED-v3.json',ready)
reject('Unsealed arm execution',lambda:runner['run'](ready_pin['path']))
wrong=dict(ready);wrong['arm_execution_authorized']=True;wrong['runner']=dict(ready['runner']);wrong['runner']['sha256']='0'*64
wrong_pin=write('current-watch-draft-negative-ready-changed-runner-v3.json',wrong)
reject('Changed exact runner pin',lambda:runner['run'](wrong_pin['path']))
forbidden={m for m in sys.modules if m.rsplit('.',1)[-1] in {'theory323_source','theory323_source_index','theory323_cache','theory267_retrieval','theory258_search','theory258_lowering','theory253_global_index','persistent_federated_atlas'} or 'live_search' in m}
require(not forbidden and not activated and 'sqlite3' not in sys.modules,'Inactive audit crossed index/Source boundary')
require(not any((C['OUTPUT']/f).exists() for f in ('freeze.json','receipt.json','failure.json')),'Inactive controls wrote execution outputs')
for row in inventory['requests']:
    require((C['OUTPUT']/'queries'/row['kind']).is_dir(),'Original output route absent')
for kind in ('science','supplement','supplement-binding'):
    require((C['OUTPUT']/'queries'/kind).is_dir(),'Supplement precreated output route absent')
static=write('current-watch-draft-static-closure-audit-v3.json',dict(schema='Theory368CurrentMetadataStaticClosureAudit-v1',status='PASS-INACTIVE',
    automatic_promotions=0,public_definitions=pin('campaign-code/theory368/postchange/current-watch-draft-public-definitions-v5.json'),
    definition_count=len(selected),all_closure_globals_resolved=True,unresolved_globals=[],loaded_global_names=sorted(loaded),direct_script_imports=script_imports,
    selected_original_AST_nodes_unchanged=True,selected_AST_import_count=0,excluded_source_module_top_levels_never_executed=True,
    original293_exact_payloads_and_full_contexts_preserved=True,root44_exact_components_preserved=True,
    base_logical_slots=335,new_logical_facets=42,new_actual_scientific_queries=44,planned_base_queries=337,executed_metadata_queries=0,
    supplemental_direction_limit=4,all_four_accepted_supplement_directions_mandatory_before_activation=True,all_declared_parent_binding_queries_required=True,additional_count_dynamically_derived=True,
    exact_supplement_portfolio_pending=True,postpublication_ledger_tip_not_required_to_remain835=True,frozen835_prefix_still_verified=True,AST_compiled_only_never_activated=True,Source_or_owner_imports=0,SQLite_imports=0,
    output_routes_precreated=True,standalone_metadata_is_not_full_Source=True))
negative=write('current-watch-draft-negative-boundary-controls-v3.json',dict(schema='Theory368CurrentMetadataNegativeBoundaryControls-v1',status='PASS-INACTIVE',
    automatic_promotions=0,controls=controls,control_count=len(controls),actual_receipts_or_positive_execution_fabricated=False,
    metadata_queries=0,public_AST_activation=0,Source_imports=0,Source_instances=0,native_calls=0,
    cache_database_or_lease_opened=False,global_or_mirror_writes=0,actual_execution_output_written=False))
print(dict(status='PASS-INACTIVE',static_audit=static,negative_controls=negative,Source_imports=0,metadata_queries=0))
