"""Publish only explicit root-selected, freshly reviewed mathematical decisions."""
from pathlib import Path
from hashlib import sha256
import copy,json,sys
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'apoly'))
from federated_atlas import manifest_chain, canonical as atlas_canonical
from theory253_global_index import grammar_chain

def data(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def compact(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x,raw=False):
 b=x if raw else data(x);assert len(b)<100_000_000,p;f=ROOT/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
NOTE='campaign-code/theory379/root/mathematical-adjudication-v1.md'
RECORDS='atlas-deltas/theory379/reviewed-records-v1.json';ADMISSION='campaign-code/theory379/root/scoped-math-admission-v1.json'
review_freeze=read('campaign-code/theory379/root/reviewed-mathematics-freeze-v1.json')
assert review_freeze['root_adjudicated'] is True
for ref in review_freeze['reviews']:
 assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref
records=read('campaign-code/theory379/root/selected-records-input-v1.json')['records']
parents={q['commitment_id'] for q in read('campaign-code/theory379/execution-scope-v1.json')['questions']}
scope=read('campaign-code/theory379/execution-scope-v1.json')
operative={tuple(x) for x in read(scope['operative_binding_view']['path'])['operative_pairs']}
assert len(records)==len({r['id'] for r in records})==23,'Theory379 root scope is exactly 23 records'
assert all(r['record_kind']=='scoped-result' and r.get('root_adjudicated') is True for r in records)
assert all(set(r['parents'])<=parents and r['parents'] for r in records)
assert all(r.get('automatic_promotions')==0 and not r.get('full_parent_closed') and not r.get('semantic_executable') for r in records)
assert all(r['authority_class']!='root-review-pending' and not r.get('root_adjudication_required',False) for r in records)
assert read('campaign-code/theory379/root/selected-records-input-v1.json').get('root_adjudicated') is True
for r in records:
 for ref in r['evidence']:
  assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')}, ref
service_registry='atlas-deltas/theory379/checked-source-services-v1.json'
service_admission='campaign-code/theory379/root/checked-service-admission-v1.json'
services=read(service_registry)['services'];service_ids={x['id'] for x in services}
previous_services=read('atlas-deltas/theory378/checked-source-services-v1.json')['services']
assert len(previous_services)==8 and len(services)==len(service_ids)==15
assert services[:len(previous_services)]==previous_services,'Preserve the exact inherited eight-service prefix'
service_decisions=read(service_admission)
assert service_decisions['adjudicated_by']=='root' and service_decisions['status']=='ADMITTED-CHECKED-INSTANCES'
assert len(service_decisions['decisions'])==len(service_ids),'Duplicate service admission decision'
assert {x['id'] for x in service_decisions['decisions']}==service_ids
assert all(next(x['record_sha256'] for x in service_decisions['decisions'] if x['id']==r['id'])==sha256(compact(r)).hexdigest() for r in services)
assert all(not x['native_source_port'] and x['automatic_promotions']==0 for x in services)
for service in services:
 for ref in [service['implementation'],*service['dependencies'],*service['evidence']]:
  assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref
for r in records:
 for service in r.get('callable_services',[]):
  sid=service if isinstance(service,str) else service.get('id',service.get('service_id'))
  assert sid in service_ids,('Unknown callable service link',sid)
assert read('campaign-code/theory379/root/root-residual-decisions-v1.json')['root_adjudicated']
assert read('campaign-code/theory379/root/complete-receiver-coverage-v1.json')['root_adjudicated']
# Preflight all publication inputs before creating immutable output.
for p in [NOTE,'campaign-code/theory379/root/coordinate-specs-v1.json','campaign-code/theory379/root/manual-input-v1.md','campaign-code/theory379/root/local-debt-lifecycle-v1.json','campaign-code/theory379/root/residual-handoff-v1.json','campaign-code/theory379/review-runtime/review-v1.json']:
 assert (ROOT/p).is_file(),p
coord_specs=read('campaign-code/theory379/root/coordinate-specs-v1.json')['coordinates']
assert len({row[0] for row in coord_specs})==len(coord_specs),'Duplicate coordinate label'
assert all(len(row)==3 and row[1] in {r['id'] for r in records} and isinstance(row[2],dict) for row in coord_specs)
baseline=read('theory379-baseline.json')
for key in ('written_atlas','written_grammar','checked_services','current_search','current_manual','coordinates'):
 ref=baseline[key];assert pin(ref['path'])==ref,('Changed campaign baseline',key)
record_ref=freeze(RECORDS,dict(schema='ReviewedFrontierRecords-v1',records=records,mathematical_results=sum(r['record_kind']=='scoped-result' for r in records),pending_questions=sum(r['record_kind']=='pending-question' for r in records),automatic_promotions=0))
admission_ref=freeze(ADMISSION,dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',status='ADMITTED-SCOPED-WITH-GUARDS',automatic_promotions=0,root_mathematics=pin(NOTE),scope_execution_complete=False,decisions=[dict(id=r['id'],record_sha256=sha256(compact(r)).hexdigest(),authority_class=r['authority_class'],original_parent_closed=False) for r in records]))
lib=copy.deepcopy(read('atlas-deltas/theory378/reviewed-frontier-manifest-v1.json'));lib['previous_manifest']=pin('atlas-deltas/theory378/reviewed-frontier-manifest-v1.json');lib['libraries'].append(dict(campaign='Theory379',admission=admission_ref,records=record_ref))
library_ref=freeze('atlas-deltas/theory379/reviewed-frontier-manifest-v1.json',lib)
freeze('theory379-discovery-backlog-v1.json',dict(schema='Theory379PersistentDiscoveryBacklog-v1',original_complete_scope=pin('campaign-code/theory379/execution-scope-v1.json'),inherited_parents=len(parents),inherited_operative_pairs=len(operative),inherited_facets=len({f for c,f in operative}),inherited_full_context_occurrences=sum(len(q['current_facet_receiver_interpretations']) for q in scope['questions']),inherited_source_actions=read('campaign-code/theory379/root/complete-receiver-coverage-v1.json')['source_actions'],new_facets=[dict(facet_id=r['id'],parents=r['parents'],question=r['remaining_operand'],completion_test=r['remaining_operand'],evidence=r['evidence'],guards=r['guards'],status='pending',scope_of_completed_local_result=r['statement'],broad_parent_closed=False,automatic_promotions=0) for r in records if r['record_kind']=='pending-question'],residual_handoff=pin('campaign-code/theory379/root/residual-handoff-v1.json'),authoritative_records=record_ref,root_admission=admission_ref,complete_successor_freeze_pending=True,automatic_promotions=0))
parentatlas='atlas-deltas/theory378/atlas/manifest.json';chain,base=manifest_chain(ROOT,parentatlas);target=json.loads(base.read_bytes());cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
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
 add['nodes'].append(dict(r,name=r['statement'],lineage='theory379',carrier=RECORDS,root_admission=admission_ref,executor=None))
 for cid in sorted(set(r['parents'])):
  add['edges'].append(dict(id='t379-rel-'+r['id']+'-'+cid,source=r['id'],target=parent_ids[cid],kind='enriches-pending-receiver',strength='scoped-written' if r['record_kind']=='scoped-result' else 'question',guards=r['guards'],parent_commitment_id=cid,semantic_executable=False,automatic_promotions=0,evidence=record_ref,full_parent_closed=False,open_frontier=True))
 add['proof_routes'].append(dict(id='t379-route-'+r['id'],name=r['statement'],carrier=RECORDS,authority_class=r['authority_class'],evidence=r['evidence'],root_admission=admission_ref,semantic_executable=False,automatic_promotions=0,full_parent_closed=False,construction_defined=r['record_kind']=='scoped-result',callable_services=r.get('callable_services',[])))
 add['residual_signatures'].append(dict(id='t379-residual-'+r['id'],parent_ids=r['parents'],question=r['remaining_operand'],guards=r['guards'],status='pending',automatic_promotions=0,evidence=record_ref,semantic_executable=False))
for i,r in enumerate(read('campaign-code/theory379/root/local-discharge-relations-v1.json')['rows'] if (ROOT/'campaign-code/theory379/root/local-discharge-relations-v1.json').exists() else []):
 add['edges'].append(dict(id='t379-local-answer-'+str(i),source=r['source'],target=parent_ids[r['commitment_id']],kind='answers-binding-local-test',closed_facet_id=r['target'],parent_commitment_id=r['commitment_id'],evidence=r['evidence'],full_parent_closed=False,semantic_executable=False,automatic_promotions=0))
meta={};deltas={}
for col in cols:
 n=len(target[col]);target[col].extend(add[col]);assert len({r['id'] for r in target[col]})==len(target[col]),col
 path='atlas-deltas/theory379/atlas/'+col+'.jsonl';raw=b''.join((atlas_canonical(dict(collection=col,ordinal=n+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(add[col]));p=freeze(path,raw,raw=True)
 meta[col]=dict(parent_length=n,delta_length=len(add[col]),target_length=len(target[col]),target_collection_digest=digest(target[col]));deltas[col]=dict(path=path,file_sha256=p['sha256'],record_count=len(add[col]))
target['active_search']='theory379-search-current-v1.json';target['reviewed_mathematical_extension']=dict(manifest=library_ref,authority_boundary='Reviewed written/source/computational/formal-kernel results and separately callable checked instances; no new native Source rule or parent closure.');target['new_counts']={c:len(add[c]) for c in cols};target['global_counts']={c:len(target[c]) for c in cols}
atlas_ref=freeze('atlas-deltas/theory379/atlas/manifest.json',dict(format_version=2,parent_manifest=parentatlas,parent_manifest_sha256=pin(parentatlas)['sha256'],parent_semantic_digest=old['target_semantic_digest'],target_semantic_digest=digest(target),collections=meta,deltas=deltas,top_level_overlay={k:v for k,v in target.items() if k not in cols}))
parentgrammar='atlas-deltas/theory378/grammar-manifest.json';og,_=grammar_chain(ROOT,parentgrammar);gm=read(parentgrammar)
written=[dict(id='t379-written-'+r['id'],name='Theory379['+r['id']+']',arity=1,input_sorts=['WrittenReceiverSpecification379'],output_sort='ScopedWrittenResult379',receiver_record_id=r['id'],guards=r['guards'],authority_class=r['authority_class'],semantic_executable=False,native_binding=None,evidence=record_ref,callable_services=r.get('callable_services',[]),automatic_promotions=0) for r in records if r['record_kind']=='scoped-result']
gpath='atlas-deltas/theory379/grammar.jsonl';raw=b''.join((atlas_canonical(dict(ordinal=len(og)+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(written));gp=freeze(gpath,raw,raw=True)
grammar_ref=freeze('atlas-deltas/theory379/grammar-manifest.json',dict(format_version=2,kind='grammar-delta',parent_manifest=parentgrammar,parent_manifest_sha256=pin(parentgrammar)['sha256'],parent_length=len(og),parent_target_digest=gm['target_digest'],delta_length=len(written),delta_path=gpath,delta_sha256=gp['sha256'],target_length=len(og)+len(written),target_digest=digest(og+written)))
freeze('theory379-mechanism-contracts-v1.json',dict(schema='ReviewedWrittenMechanismDelta-v1',parent_inventory=pin('theory369-mechanism-contracts-v1.json'),contracts=written,root_admission=admission_ref,new_native_rules=0,new_native_interfaces=0,new_written_contracts=len(written),automatic_promotions=0,semantic_executable=False))
# Explicit coordinate names preserve the exact receiver and values in evidence.
coord_specs=read('campaign-code/theory379/root/coordinate-specs-v1.json')['coordinates']
byid={r['id']:r for r in records}
coords=[]
for label,ident,values in coord_specs:
 r=byid[ident];coords.append(dict(id='t379-coordinate-'+label,name=label,coordinate_type='Scoped exact mathematical invariants and guarded parameters',carrier=ident,coefficient='See exact receiver/source/domain/orientation guards',axes=[dict(name='named_invariant',labels=list(values))],values=values,exact=True,evidence=r['evidence'],guards=r['guards'],authority=r['authority_class'],semantic_executable=False,automatic_promotions=0))
cp='theory379-coordinate-delta.jsonl';cr=freeze(cp,b''.join((atlas_canonical(r)+'\n').encode('ascii') for r in coords),raw=True);pc=read('theory378-coordinate-delta.json')
coord=freeze('theory379-coordinate-delta.json',dict(schema='CoordinateRegistryAppendDelta-v1',parent_manifest=pin('theory378-coordinate-delta.json'),parent_delta=pc['jsonl'],parent_delta_sha256=pc['jsonl_sha256'],parent_count=pc['target_count'],new_count=len(coords),target_count=pc['target_count']+len(coords),jsonl=cp,jsonl_sha256=cr['sha256'],digest=digest(coords),records=coords,main_adjudicated=True,automatic_promotions=0))
cfg=copy.deepcopy(read('theory378-search-current-v3.json'));cfg.update(schema='Theory379CurrentSearch-v1',documentation_revision='theory379-v1',immutable_configuration='theory379-search-current-v1.json',immutable_manual='theory379-search-manual-v1.md',manual='theory379-search-manual-v1.md',status='Theory379 reviewed mathematical extension installed; full scope closure recorded separately.',closing_campaign_gate=pin('theory378-closure-v1.json'),current_written_atlas=atlas_ref,current_written_grammar=grammar_ref,current_written_coordinates=coord)
previous_cfg=read('theory378-search-current-v3.json')
cfg['historical_theory378_documentation']={key:copy.deepcopy(previous_cfg[key]) for key in ('documentation_revision','documentation_change','previous_documentation_configuration','immutable_configuration','immutable_manual','manual')}
cfg['previous_documentation_configuration']=pin('theory378-search-current-v3.json')
cfg['documentation_change']='Theory379 publishes 23 root-adjudicated scoped records and seven new separately callable services, retaining the eight inherited services and native 427/439 installation.'
cfg['current_documentation_ancestry']=dict(configuration=pin('theory378-search-current-v3.json'),manual=pin('theory378-search-manual-v3.md'),publication_report='theory379-scoped-math-publication-v1.json',scope_closure_recorded_separately=True)
cfg['historical_theory378_recurrent_lanes']=cfg['recurrent_lanes'];cfg['recurrent_lanes']=dict(automatic_promotions=0,blind='campaign-code/theory379/blind/advisory-v1.json',conditioned='halo-deltas/theory379/manifest.json',corpus=['campaign-code/theory379/analytic/advisory-v1.json','campaign-code/theory379/geometry/advisory-v1.json','campaign-code/theory379/integral-history/final-seal-v1.json'],trajectory='campaign-code/theory379/trajectory/manifest-v1.json',closure_required=True)
cfg['reviewed_frontier']['manifest']=library_ref
cfg['closing_campaign_gate_is_historical']=True
cfg['local_debt_lifecycle']=pin('campaign-code/theory379/root/local-debt-lifecycle-v1.json')
cfg['local_debt_lifecycle_authority']='Documentary receiver-local lifecycle; historical record bytes retained, not an executable search filter or a broad-parent closure.'
cfg['checked_source_services']=dict(manifest=pin(service_registry),admission=pin(service_admission),entrypoint='apoly/checked_source_service.py',dispatcher=pin('apoly/checked_source_service.py'),services=len(services),native_ports=0,automatic_promotions=0,status='Separately callable checked instances; requires supplied literal receiver; no native Source composition')
cfg['policy_bound_native_search']=dict(entrypoint='apoly/policy_bound_search.py',implementation=pin('apoly/policy_bound_search.py'),review=pin('campaign-code/theory379/review-runtime/review-v1.json'),historical_policy=pin('discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md'),current_policy=pin('AGENTS.md'),prepare='python apoly/policy_bound_search.py prepare --directory SIBLING_DIRECTORY --config theory379-search-current-v1.json',run='python apoly/policy_bound_search.py run --directory SIBLING_DIRECTORY -- COMMAND',isolated_explicit_view=True,live_root_native_policy_rejection_preserved=True,native_rules=427,native_interfaces=439,automatic_promotions=0)
assert cfg['runtime_revision']['native_rules']==427 and cfg['runtime_revision']['native_interfaces']==439
freeze('theory379-search-current-v1.json',cfg);(ROOT/'search-current.json').write_bytes(data(cfg))
total=sum(len(read(e['records']['path'])['records']) for e in lib['libraries']);scoped=sum(read(e['records']['path'])['mathematical_results'] for e in lib['libraries']);pending=total-scoped
manual=(ROOT/'campaign-code/theory379/root/manual-input-v1.md').read_text().replace('{total}',str(total)).replace('{scoped}',str(scoped)).replace('{pending}',str(pending))
freeze('theory379-search-manual-v1.md',manual.encode(),raw=True);(ROOT/'search-manual.md').write_bytes(manual.encode())
report=freeze('theory379-scoped-math-publication-v1.json',dict(schema='Theory379ScopedMathematicsPublication-v1',root_admission=admission_ref,records=record_ref,search_library=library_ref,atlas=atlas_ref,grammar=grammar_ref,coordinates=coord,global_counts={c:len(target[c]) for c in cols},new_counts={c:len(add[c]) for c in cols},scoped_mathematical_records=len(written),pending_new_questions=len(records)-len(written),cumulative_reviewed_records=total,cumulative_scoped=scoped,cumulative_pending=pending,new_native_rules=0,new_native_interfaces=0,new_checked_services=len(services)-len(read('atlas-deltas/theory378/checked-source-services-v1.json')['services']),total_checked_services=len(services),checked_service_registry=pin(service_registry),automatic_promotions=0))
print(json.dumps(dict(status='PUBLISHED-SCOPED-MATH',records=len(records),publication=report,cumulative=total,automatic_promotions=0),indent=2))
