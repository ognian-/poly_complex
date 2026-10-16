from campaign_context_v2 import load_baseline, execution_scope_path
"""Publish only explicit root-selected, freshly reviewed mathematical decisions."""
from pathlib import Path
from hashlib import sha256
import copy,json,sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir());sys.path.insert(0,str(ROOT/'apoly'))
from federated_atlas import manifest_chain, canonical as atlas_canonical
from theory253_global_index import grammar_chain

from publication_io_v1 import read, pin, freeze, data, compact, canon, raw_bytes, exists, require_runner, stage_ledger
require_runner()
from campaign_context_v2 import load_capture
from compact_questions_v1 import current_contexts, resolve_questions
capture=load_capture()
from input_versions_v1 import input_path
from root_contract_v1 import contract_input_path
from native_admission_v5 import validate_native, native_declarations, install_configuration
from optional_search_admission_v1 import validate_optional_search, install_optional_search
from preflight_v3 import validate as publication_preflight
publication_preflight('publish')
NOTE='campaign-code/theory424/root/mathematical-adjudication-v1.md'
RECORDS='atlas-deltas/theory424/reviewed-records-v1.json';ADMISSION='campaign-code/theory424/root/scoped-math-publication-admission-v1.json'
review_freeze=read(input_path('reviewed_mathematics'))
assert review_freeze['root_adjudicated'] is True
assert review_freeze['reviews'] and review_freeze['lane_advisories']
for ref in [*review_freeze['reviews'],*review_freeze['lane_advisories']]:
 assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref
records=read(input_path('selected_records'))['records']
parents={q['commitment_id'] for q in read(execution_scope_path())['questions']}
scope=read(execution_scope_path())
operative={tuple(x) for x in read(scope['operative_binding_view']['path'])['operative_pairs']}
contract=read('campaign-code/theory424/root/publication-contract-v1.json')
# V4: exact root-selected current document/coordinate revisions; old evidence stays frozen.
import re
def current_document(role,stem,extension):
 ref=contract[role]
 assert set(ref)=={'path','bytes','sha256'}
 assert re.fullmatch('campaign-code/theory424/root/'+re.escape(stem)+r'-v[1-9][0-9]*\.'+extension,ref['path'])
 assert pin(ref['path'])==ref
 path=ROOT/ref['path'];assert not path.is_symlink() and path.resolve()==path
 return ref['path']
NOTE=current_document('mathematical_adjudication','mathematical-adjudication','md')
COORD=current_document('coordinate_specification','coordinate-specs','json')
assert contract['root_adjudicated'] is True and contract['automatic_promotions']==0
# V12: optional retrieval comes only from the exact selected root-decision pin.
optional_search=validate_optional_search(contract,read,pin)
native_admission=validate_native(contract)
native_rules,native_interfaces=native_declarations(contract,native_admission)
assert type(contract['record_count']) is int and contract['record_count']>0
assert len(records)==len({r['id'] for r in records})==contract['record_count'],'Selected record count differs from the explicit root contract'
assert all(r['record_kind']=='scoped-result' and r.get('root_adjudicated') is True for r in records)
assert all(set(r['parents'])<=parents and r['parents'] for r in records)
assert all(r.get('automatic_promotions')==0 and not r.get('full_parent_closed') and not r.get('semantic_executable') and type(r.get('native_ports'))is int and r['native_ports']==0 for r in records)
assert all(r['authority_class']!='root-review-pending' and not r.get('root_adjudication_required',False) for r in records)
assert read(input_path('selected_records')).get('root_adjudicated') is True
for r in records:
 for ref in r['evidence']:
  assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')}, ref
service_registry='atlas-deltas/theory424/checked-source-services-v1.json'
service_admission='campaign-code/theory424/root/checked-service-admission-v1.json'
assert read(service_registry)['schema']=='CheckedSourceServiceRegistry-v2'
qualification_ref=read(service_registry)['receiver_qualifications']
assert pin(qualification_ref['path'])==qualification_ref
assert read(qualification_ref['path'])['root_adjudicated'] is True
services=read(service_registry)['services'];service_ids={x['id'] for x in services}
previous_services=read('atlas-deltas/theory423/checked-source-services-v1.json')['services']
assert len(previous_services)==capture['previous_checked_service_count']
assert type(contract['new_checked_services']) is int and contract['new_checked_services']>=0
assert len(services)==len(service_ids)==len(previous_services)+contract['new_checked_services']
assert services[:len(previous_services)]==previous_services,'Preserve the exact exact captured inherited service prefix'
service_decisions=read(service_admission)
assert service_decisions['adjudicated_by']=='root' and service_decisions['status']=='ADMITTED-CHECKED-INSTANCES'
assert len(service_decisions['decisions'])==len(service_ids),'Duplicate service admission decision'
assert {x['id'] for x in service_decisions['decisions']}==service_ids
assert all(next(x['record_sha256'] for x in service_decisions['decisions'] if x['id']==r['id'])==sha256(compact(r)).hexdigest() for r in services)
assert all(not x['native_source_port'] and x['automatic_promotions']==0 for x in services)
for service in services:
 for ref in [service['implementation'],*service['dependencies'],*service['evidence']]:
  assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref
from callable_metadata_qualification_v1 import validate as validate_callable_metadata
callable_metadata_check=validate_callable_metadata(records,service_ids,pin(input_path('selected_records')),read,pin)
assert read(input_path('residual_decisions'))['root_adjudicated']
assert read('campaign-code/theory424/root/complete-receiver-coverage-v1.json.gz')['root_adjudicated']
# Preflight all publication inputs before creating immutable output.
from publication_evidence_v2 import ADOPTION
for p in [NOTE,COORD,'campaign-code/theory424/root/manual-input-v2.md',input_path('local_debt_lifecycle'),input_path('residual_handoff'),read(ADOPTION)['roles']['runtime']['path']]:
 assert exists(p),p
coord_specs=read(COORD)['coordinates']
assert len({row[0] for row in coord_specs})==len(coord_specs)==contract['coordinate_count'],'Coordinate count or duplicate label'
assert all(len(row)==3 and row[1] in {r['id'] for r in records} and isinstance(row[2],dict) for row in coord_specs)
baseline=load_baseline()
for key in ('written_atlas','written_grammar','checked_services','current_search','current_manual','coordinates'):
 ref=baseline[key];assert pin(ref['path'])==ref,('Changed campaign baseline',key)
record_ref=freeze(RECORDS,dict(schema='ReviewedFrontierRecords-v1',records=records,mathematical_results=sum(r['record_kind']=='scoped-result' for r in records),pending_questions=sum(r['record_kind']=='pending-question' for r in records),automatic_promotions=0))
admission_ref=freeze(ADMISSION,dict(schema='ReviewedFrontierAdmission-v1',callable_metadata_qualification=callable_metadata_check,root_decision=pin(contract_input_path('scoped_math_admission')),adjudicated_by='root',status='ADMITTED-SCOPED-WITH-GUARDS',automatic_promotions=0,root_mathematics=pin(NOTE),scope_execution_complete=False,decisions=[dict(id=r['id'],record_sha256=sha256(compact(r)).hexdigest(),authority_class=r['authority_class'],original_parent_closed=False) for r in records]))
previous_search=read(capture['current_search']['path']);previous_frontier=previous_search['reviewed_frontier']['manifest']
assert pin(previous_frontier['path'])==previous_frontier,'Captured operative predecessor frontier changed'
lib=copy.deepcopy(read(previous_frontier['path']));lib['previous_manifest']=previous_frontier;lib['libraries'].append(dict(campaign='Theory424',admission=admission_ref,records=record_ref))
library_ref=freeze('atlas-deltas/theory424/reviewed-frontier-manifest-v1.json',lib)
from current_frontier_fields_v1 import current_frontier_fields
frontier_fields=current_frontier_fields(capture,pin(input_path('successor_portfolio')),pin(input_path('selected_records')),read,pin)
freeze('theory424-discovery-backlog-v1.json',dict(schema='Theory424PersistentDiscoveryBacklog-v1',**frontier_fields,original_complete_scope=pin(execution_scope_path()),inherited_parents=len(parents),inherited_operative_pairs=len(operative),inherited_facets=len({f for c,f in operative}),inherited_full_context_occurrences=sum(len(current_contexts(q)) for q in resolve_questions(scope)),inherited_source_actions=read('campaign-code/theory424/root/complete-receiver-coverage-v1.json.gz')['source_actions'],new_facets=[dict(facet_id=r['id'],parents=r['parents'],question=r['remaining_operand'],completion_test=r['remaining_operand'],evidence=r['evidence'],guards=r['guards'],status='pending',scope_of_completed_local_result=r['statement'],broad_parent_closed=False,automatic_promotions=0) for r in records if r['record_kind']=='pending-question'],residual_handoff=pin(input_path('residual_handoff')),authoritative_records=record_ref,root_admission=admission_ref,complete_successor_freeze_pending=True,automatic_promotions=0))
parentatlas='atlas-deltas/theory423/atlas/manifest.json';chain,base=manifest_chain(ROOT,parentatlas);target=json.loads(base.read_bytes());cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
for entry in chain:
 m=entry['data']
 for col in cols:
  assert len(target[col])==m['collections'][col]['parent_length']
  raw=(ROOT/m['deltas'][col]['path']).read_bytes();assert sha256(raw).hexdigest()==m['deltas'][col]['file_sha256']
  for line in raw.splitlines():
   item=json.loads(line);assert item['collection']==col and item['ordinal']==len(target[col]);target[col].append(item['payload'])
  assert len(target[col])==m['collections'][col]['target_length']
 target=dict(m['top_level_overlay'],**{c:target[c] for c in cols})
digest=lambda x:sha256(atlas_canonical(x).encode('ascii')).hexdigest();old=chain[-1]['data'];assert digest(target)==old['target_semantic_digest']
parent_ids={}
for cid in parents:
 matches=[r['id'] for r in target['nodes'] if 'question' in r['id'] and r['id'].endswith('-'+cid)];assert matches,cid;parent_ids[cid]=sorted(matches)[0]
add={c:[] for c in cols}
for r in records:
 add['nodes'].append(dict(r,name=r['statement'],lineage='theory424',carrier=RECORDS,root_admission=admission_ref,executor=None))
 for cid in sorted(set(r['parents'])):
  add['edges'].append(dict(id='t424-rel-'+r['id']+'-'+cid,source=r['id'],target=parent_ids[cid],kind='enriches-pending-receiver',strength='scoped-written' if r['record_kind']=='scoped-result' else 'question',guards=r['guards'],parent_commitment_id=cid,semantic_executable=False,automatic_promotions=0,evidence=record_ref,full_parent_closed=False,open_frontier=True))
 add['proof_routes'].append(dict(id='t424-route-'+r['id'],name=r['statement'],carrier=RECORDS,authority_class=r['authority_class'],evidence=r['evidence'],root_admission=admission_ref,semantic_executable=False,automatic_promotions=0,full_parent_closed=False,construction_defined=r['record_kind']=='scoped-result',callable_services=r.get('callable_services',[])))
 add['residual_signatures'].append(dict(id='t424-residual-'+r['id'],parent_ids=r['parents'],question=r['remaining_operand'],guards=r['guards'],status='pending',automatic_promotions=0,evidence=record_ref,semantic_executable=False))
for i,r in enumerate(read('campaign-code/theory424/root/local-discharge-relations-v1.json')['rows']):
 add['edges'].append(dict(id='t424-local-answer-'+str(i),source=r['source'],target=parent_ids[r['commitment_id']],kind='answers-binding-local-test',closed_facet_id=r['target'],parent_commitment_id=r['commitment_id'],evidence=r['evidence'],full_parent_closed=False,semantic_executable=False,automatic_promotions=0))
meta={};deltas={}
for col in cols:
 n=len(target[col]);target[col].extend(add[col]);assert len({r['id'] for r in target[col]})==len(target[col]),col
 path='atlas-deltas/theory424/atlas/'+col+'.jsonl';raw=b''.join((atlas_canonical(dict(collection=col,ordinal=n+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(add[col]));p=freeze(path,raw,raw=True)
 meta[col]=dict(parent_length=n,delta_length=len(add[col]),target_length=len(target[col]),target_collection_digest=digest(target[col]));deltas[col]=dict(path=path,file_sha256=p['sha256'],record_count=len(add[col]))
target['active_search']='theory424-search-current-v1.json';target['reviewed_mathematical_extension']=dict(manifest=library_ref,authority_boundary='Reviewed written/source/computational/formal-kernel results and separately callable checked instances; no new native Source rule or parent closure.');target['current_campaign_native_additions']=dict(admission=contract.get('native_composition_admission'),new_native_rules=len(native_rules),new_native_interfaces=len(native_interfaces),component_dispatch=True,source_owner_replaced=False,automatic_promotions=0);target['new_counts']={c:len(add[c]) for c in cols};target['global_counts']={c:len(target[c]) for c in cols}
atlas_ref=freeze('atlas-deltas/theory424/atlas/manifest.json',dict(format_version=2,parent_manifest=parentatlas,parent_manifest_sha256=pin(parentatlas)['sha256'],parent_semantic_digest=old['target_semantic_digest'],target_semantic_digest=digest(target),collections=meta,deltas=deltas,top_level_overlay={k:v for k,v in target.items() if k not in cols}))
parentgrammar='atlas-deltas/theory423/grammar-manifest.json';og,_=grammar_chain(ROOT,parentgrammar);gm=read(parentgrammar)
written=[dict(id='t424-written-'+r['id'],name='Theory424['+r['id']+']',arity=1,input_sorts=['WrittenReceiverSpecification390'],output_sort='ScopedWrittenResult390',receiver_record_id=r['id'],guards=r['guards'],authority_class=r['authority_class'],semantic_executable=False,native_binding=None,evidence=record_ref,callable_services=r.get('callable_services',[]),automatic_promotions=0) for r in records if r['record_kind']=='scoped-result']
grammar_additions=written+native_rules+native_interfaces
assert len({r['id'] for r in og+grammar_additions})==len(og)+len(grammar_additions),'Duplicate grammar declaration'
gpath='atlas-deltas/theory424/grammar.jsonl';raw=b''.join((atlas_canonical(dict(ordinal=len(og)+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(grammar_additions));gp=freeze(gpath,raw,raw=True)
grammar_ref=freeze('atlas-deltas/theory424/grammar-manifest.json',dict(format_version=2,kind='grammar-delta',parent_manifest=parentgrammar,parent_manifest_sha256=pin(parentgrammar)['sha256'],parent_length=len(og),parent_target_digest=gm['target_digest'],delta_length=len(grammar_additions),delta_path=gpath,delta_sha256=gp['sha256'],target_length=len(og)+len(grammar_additions),target_digest=digest(og+grammar_additions)))
freeze('theory424-mechanism-contracts-v1.json',dict(schema='ReviewedWrittenMechanismDelta-v1',parent_inventory=pin('theory423-mechanism-contracts-v1.json'),contracts=written,root_admission=admission_ref,native_rule_declarations=native_rules,native_interface_declarations=native_interfaces,native_composition_admission=contract.get('native_composition_admission'),new_native_rules=len(native_rules),new_native_interfaces=len(native_interfaces),new_written_contracts=len(written),automatic_promotions=0,semantic_executable=False,semantic_executable_scope='The contracts field contains written rows; native declarations are separately admitted and explicitly executable.'))
# Explicit coordinate names preserve the exact receiver and values in evidence.
coord_specs=read(COORD)['coordinates']
byid={r['id']:r for r in records}
coords=[]
for label,ident,values in coord_specs:
 r=byid[ident];coords.append(dict(id='t424-coordinate-'+label,name=label,coordinate_type='Scoped exact mathematical invariants and guarded parameters',carrier=ident,coefficient='See exact receiver/source/domain/orientation guards',axes=[dict(name='named_invariant',labels=list(values))],values=values,exact=True,evidence=r['evidence'],guards=r['guards'],authority=r['authority_class'],semantic_executable=False,automatic_promotions=0))
cp='theory424-coordinate-delta.jsonl';cr=freeze(cp,b''.join((atlas_canonical(r)+'\n').encode('ascii') for r in coords),raw=True);pc=read('theory423-coordinate-delta.json')
coord=freeze('theory424-coordinate-delta.json',dict(schema='CoordinateRegistryAppendDelta-v1',parent_manifest=pin('theory423-coordinate-delta.json'),parent_delta=pc['jsonl'],parent_delta_sha256=pc['jsonl_sha256'],parent_count=pc['target_count'],new_count=len(coords),target_count=pc['target_count']+len(coords),jsonl=cp,jsonl_sha256=cr['sha256'],digest=digest(coords),records=coords,main_adjudicated=True,automatic_promotions=0))
cfg=copy.deepcopy(read(capture['current_search']['path']));cfg.update(schema='Theory424CurrentSearch-v1',documentation_revision='theory424-v1',immutable_configuration='theory424-search-current-v1.json',immutable_manual='theory424-search-manual-v1.md',manual='theory424-search-manual-v1.md',status='Theory424 reviewed mathematical extension installed; full scope closure recorded separately.',closing_campaign_gate=pin('theory417-closure-v1.json'),current_written_atlas=atlas_ref,current_written_grammar=grammar_ref,current_written_coordinates=coord)
previous_cfg=read(capture['current_search']['path'])
cfg['historical_theory423_documentation']={key:copy.deepcopy(previous_cfg[key]) for key in ('documentation_revision','documentation_change','previous_documentation_configuration','immutable_configuration','immutable_manual','manual')}
cfg['previous_documentation_configuration']=capture['current_search']
cfg['documentation_change']=f"Theory424 publishes {len(records)} root-adjudicated scoped records and {len(services)-len(previous_services)} new separately callable services, retaining all {len(previous_services)} inherited services and native {capture['native_rules']}/{capture['native_interfaces']} installation. Separately admitted component additions are {len(native_rules)}/{len(native_interfaces)}, giving current entrypoint union {capture['current_entrypoint_rule_union']+len(native_rules)}/{capture['current_entrypoint_interface_union']+len(native_interfaces)}; written rows remain nonnative."
cfg['current_documentation_ancestry']=dict(configuration=capture['current_search'],manual=capture['current_manual'],publication_report='theory424-scoped-math-publication-v1.json',scope_closure_recorded_separately=True)
cfg['historical_theory423_recurrent_lanes']=cfg['recurrent_lanes'];cfg['recurrent_lanes']=dict(automatic_promotions=0,blind=read('campaign-code/theory424/root/blind-publication-adjudication-v1.json')['packet']['path'],conditioned='halo-deltas/theory424/manifest.json',corpus=[ref['path'] for ref in review_freeze['lane_advisories']],trajectory='campaign-code/theory424/trajectory/publication-manifest-v1.json',closure_required=True)
cfg['reviewed_frontier']['manifest']=library_ref
cfg['entrypoint']=previous_cfg['entrypoint']
cfg['reviewed_frontier']['entrypoint']='apoly/reviewed_frontier_qualified.py'
record_qualifications=contract_input_path('reviewed_record_qualifications')
rq=read(record_qualifications)
assert rq['root_adjudicated'] is True and rq['adjudicated_by']=='root' and rq['automatic_promotions']==0
cfg['reviewed_frontier']['current_receiver_qualifications']=pin(record_qualifications)
cfg['reviewed_frontier']['required_qualification_record_ids']=[q['record_id'] for q in rq['qualifications']]
cfg['reviewed_frontier']['operator_dependencies'] += [pin(p) for p in ['apoly/current_atlas_search_qualified.py','apoly/reviewed_frontier_qualified.py']]
cfg['reviewed_frontier']['returned_metadata_policy']='Detached current qualified views retain exact historical record hashes and root correction evidence; historical bytes remain unchanged.'

cfg['closing_campaign_gate_is_historical']=True
cfg['root_input_versions']=pin('campaign-code/theory424/root/input-versions-v1.json')
cfg['local_debt_lifecycle']=pin(input_path('local_debt_lifecycle'))
cfg['local_debt_lifecycle_authority']='Documentary receiver-local lifecycle; historical record bytes retained, not an executable search filter or a broad-parent closure.'
cfg['checked_source_services']=dict(manifest=pin(service_registry),admission=pin(service_admission),entrypoint='apoly/checked_source_service_qualified.py',dispatcher=pin('apoly/checked_source_service_qualified.py'),services=len(services),native_ports=0,automatic_promotions=0,registry_version=2,mandatory_receiver_qualifications=True,status='Separately callable checked instances with mandatory current receiver qualifications; supplied literal receiver required; no native Source composition')
# Carry the captured, reviewed qualified policy route. Never restore the old
# unqualified wrapper by reconstructing it from a historical literal path.
policy_route=copy.deepcopy(previous_cfg['policy_bound_native_search'])
assert policy_route['entrypoint'] in ('apoly/policy_bound_search_393.py','apoly/policy_bound_search_415.py','apoly/policy_bound_search_416.py','apoly/policy_bound_search_417.py')
assert policy_route['implementation']==pin(policy_route['entrypoint'])
assert policy_route['qualified_entrypoint']==pin(cfg['entrypoint'])
assert policy_route['current_policy']==pin('AGENTS.md')
assert policy_route['historical_policy']==pin('discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md')
assert policy_route['automatic_promotions']==0
assert policy_route['native_rules']==capture['native_rules'] and policy_route['native_interfaces']==capture['native_interfaces']
policy_route['prepare']='python3 '+policy_route['entrypoint']+' prepare --directory SIBLING_DIRECTORY --config theory424-search-current-v1.json'
policy_route['run']='python3 '+policy_route['entrypoint']+' run --directory SIBLING_DIRECTORY -- COMMAND'
cfg['policy_bound_native_search']=policy_route
assert cfg['runtime_revision']['native_rules']==capture['native_rules'] and cfg['runtime_revision']['native_interfaces']==capture['native_interfaces']
assert cfg['data']==previous_cfg['data'] and cfg['data_dependency']==previous_cfg['data_dependency'],'Native data changed without separate reviewed workflow'
assert cfg['runtime_revision']==previous_cfg['runtime_revision'],'Native runtime revision changed'
assert (ROOT/'search-current.json').read_bytes()==(ROOT/capture['current_search']['path']).read_bytes(),'Current configuration no longer equals the pinned parent'
assert (ROOT/'search-manual.md').read_bytes()==(ROOT/capture['current_manual']['path']).read_bytes(),'Current manual no longer equals the pinned parent'
cfg=install_configuration(cfg,contract,native_admission,capture)
cfg=install_optional_search(cfg,optional_search)
freeze('theory424-search-current-v1.json',cfg)
total=sum(len(read(e['records']['path'])['records']) for e in lib['libraries']);scoped=sum(read(e['records']['path'])['mathematical_results'] for e in lib['libraries']);pending=total-scoped
manual=(ROOT/'campaign-code/theory424/root/manual-input-v2.md').read_text().replace('{total}',str(total)).replace('{scoped}',str(scoped)).replace('{pending}',str(pending)).replace('{new_records}',str(len(records))).replace('{new_services}',str(len(services)-len(previous_services))).replace('{services}',str(len(services)))
freeze('theory424-search-manual-v1.md',manual.encode(),raw=True)
report=freeze('theory424-scoped-math-publication-v1.json',dict(schema='Theory424ScopedMathematicsPublication-v1',callable_metadata_qualification=callable_metadata_check,optional_search_admission=None if optional_search is None else optional_search['admission'],root_input_versions=pin('campaign-code/theory424/root/input-versions-v1.json'),root_admission=admission_ref,records=record_ref,search_library=library_ref,atlas=atlas_ref,grammar=grammar_ref,coordinates=coord,global_counts={c:len(target[c]) for c in cols},new_counts={c:len(add[c]) for c in cols},scoped_mathematical_records=len(written),pending_new_questions=len(records)-len(written),cumulative_reviewed_records=total,cumulative_scoped=scoped,cumulative_pending=pending,new_native_rules=len(native_rules),new_native_interfaces=len(native_interfaces),native_composition_admission=contract.get('native_composition_admission'),new_checked_services=len(services)-len(read('atlas-deltas/theory423/checked-source-services-v1.json')['services']),total_checked_services=len(services),checked_service_registry=pin(service_registry),automatic_promotions=0))
print(json.dumps(dict(status='PUBLISHED-SCOPED-MATH',records=len(records),publication=report,cumulative=total,automatic_promotions=0),indent=2))
