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
 b=x if raw else data(x);f=ROOT/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
NOTE='campaign-code/theory373/root/sinc-source-qualification-v1.md'
RECORDS='atlas-deltas/theory373/late/reviewed-records-v1.json';ADMISSION='campaign-code/theory373/root/late-scoped-admission-v1.json'
assert read('campaign-code/theory373/root/late-mathematical-freeze-v1.json')['root_adjudicated'] is True
records=read('campaign-code/theory373/root/late-selected-records-input-v1.json')['records']
parents={q['commitment_id'] for q in read('campaign-code/theory373/execution-scope-v1.json')['questions']}
assert len(parents)==63 and all(set(r['parents'])<=parents for r in records)
record_ref=freeze(RECORDS,dict(schema='ReviewedFrontierRecords-v1',records=records,mathematical_results=sum(r['record_kind']=='scoped-result' for r in records),pending_questions=sum(r['record_kind']=='pending-question' for r in records),automatic_promotions=0))
admission_ref=freeze(ADMISSION,dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',status='ADMITTED-SCOPED-WITH-GUARDS',automatic_promotions=0,root_mathematics=pin(NOTE),scope_execution_complete=False,decisions=[dict(id=r['id'],record_sha256=sha256(compact(r)).hexdigest(),authority_class=r['authority_class'],original_parent_closed=False) for r in records]))
lib=copy.deepcopy(read('atlas-deltas/theory373/reviewed-frontier-manifest-v1.json'));lib['libraries'].append(dict(campaign='Theory373',admission=admission_ref,records=record_ref))
library_ref=freeze('atlas-deltas/theory373/reviewed-frontier-manifest-v2.json',lib)
freeze('theory373-discovery-backlog-v2.json',dict(schema='Theory373PersistentDiscoveryBacklog-v2',parent=pin('theory373-discovery-backlog-v1.json'),original_complete_scope=pin('campaign-code/theory373/execution-scope-v1.json'),inherited_parents=63,inherited_operative_pairs=1734,inherited_facets=435,inherited_full_context_occurrences=4665,inherited_source_actions=46,new_facets=[dict(facet_id=r['id'],parents=r['parents'],question=r['remaining_operand'],completion_test=r['remaining_operand'],evidence=r['evidence'],guards=r['guards'],status='pending',scope_of_completed_local_result=r['statement'],broad_parent_closed=False,automatic_promotions=0) for r in records],authoritative_records=record_ref,root_admission=admission_ref,complete_successor_freeze_pending=True,automatic_promotions=0))
parentatlas='atlas-deltas/theory373/atlas/manifest.json';chain,base=manifest_chain(ROOT,parentatlas);target=json.loads(base.read_bytes());cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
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
 add['nodes'].append(dict(r,name=r['statement'],lineage='theory373',carrier=RECORDS,root_admission=admission_ref,executor=None))
 for cid in sorted(set(r['parents'])):
  add['edges'].append(dict(id='t373-rel-'+r['id']+'-'+cid,source=r['id'],target=parent_ids[cid],kind='enriches-pending-receiver',strength='scoped-written' if r['record_kind']=='scoped-result' else 'question',guards=r['guards'],parent_commitment_id=cid,semantic_executable=False,automatic_promotions=0,evidence=record_ref,full_parent_closed=False,open_frontier=True))
 add['proof_routes'].append(dict(id='t373-route-'+r['id'],name=r['statement'],carrier=RECORDS,authority_class=r['authority_class'],evidence=r['evidence'],root_admission=admission_ref,semantic_executable=False,automatic_promotions=0,full_parent_closed=False,construction_defined=r['record_kind']=='scoped-result'))
 add['residual_signatures'].append(dict(id='t373-residual-'+r['id'],parent_ids=r['parents'],question=r['remaining_operand'],guards=r['guards'],status='pending',automatic_promotions=0,evidence=record_ref,semantic_executable=False))
for i,r in enumerate(read('campaign-code/theory373/root/local-discharge-relations-v1.json')['rows']):
 add['edges'].append(dict(id='t373-local-answer-'+str(i),source=r['source'],target=parent_ids[r['commitment_id']],kind='answers-binding-local-test',closed_facet_id=r['target'],parent_commitment_id=r['commitment_id'],evidence=r['evidence'],full_parent_closed=False,semantic_executable=False,automatic_promotions=0))
meta={};deltas={}
for col in cols:
 n=len(target[col]);target[col].extend(add[col]);assert len({r['id'] for r in target[col]})==len(target[col]),col
 path='atlas-deltas/theory373/late/atlas/'+col+'.jsonl';raw=b''.join((atlas_canonical(dict(collection=col,ordinal=n+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(add[col]));p=freeze(path,raw,raw=True)
 meta[col]=dict(parent_length=n,delta_length=len(add[col]),target_length=len(target[col]),target_collection_digest=digest(target[col]));deltas[col]=dict(path=path,file_sha256=p['sha256'],record_count=len(add[col]))
target['active_search']='theory373-search-current-v2.json';target['reviewed_mathematical_extension']=dict(manifest=library_ref,authority_boundary='Scoped reviewed written/source/computational/formal-kernel results; no new native rule or parent closure.');target['new_counts']={c:len(add[c]) for c in cols};target['global_counts']={c:len(target[c]) for c in cols}
atlas_ref=freeze('atlas-deltas/theory373/late/atlas/manifest.json',dict(format_version=2,parent_manifest=parentatlas,parent_manifest_sha256=pin(parentatlas)['sha256'],parent_semantic_digest=old['target_semantic_digest'],target_semantic_digest=digest(target),collections=meta,deltas=deltas,top_level_overlay={k:v for k,v in target.items() if k not in cols}))
parentgrammar='atlas-deltas/theory373/grammar-manifest.json';og,_=grammar_chain(ROOT,parentgrammar);gm=read(parentgrammar)
written=[dict(id='t373-written-'+r['id'],name='Theory373['+r['id']+']',arity=1,input_sorts=['WrittenReceiverSpecification373'],output_sort='ScopedWrittenResult373',receiver_record_id=r['id'],guards=r['guards'],authority_class=r['authority_class'],semantic_executable=False,native_binding=None,evidence=record_ref,automatic_promotions=0) for r in records if r['record_kind']=='scoped-result']
gpath='atlas-deltas/theory373/late/grammar.jsonl';raw=b''.join((atlas_canonical(dict(ordinal=len(og)+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(written));gp=freeze(gpath,raw,raw=True)
grammar_ref=freeze('atlas-deltas/theory373/late/grammar-manifest.json',dict(format_version=2,kind='grammar-delta',parent_manifest=parentgrammar,parent_manifest_sha256=pin(parentgrammar)['sha256'],parent_length=len(og),parent_target_digest=gm['target_digest'],delta_length=len(written),delta_path=gpath,delta_sha256=gp['sha256'],target_length=len(og)+len(written),target_digest=digest(og+written)))
freeze('theory373-mechanism-contracts-v2.json',dict(schema='ReviewedWrittenMechanismDelta-v1',parent_inventory=pin('theory369-mechanism-contracts-v1.json'),contracts=written,root_admission=admission_ref,new_native_rules=0,new_native_interfaces=0,new_written_contracts=len(written),automatic_promotions=0,semantic_executable=False))
# Explicit coordinate names preserve the exact receiver and values in evidence.
coord_specs=read('campaign-code/theory373/root/late-coordinate-specs-v1.json')['coordinates']
byid={r['id']:r for r in records}
coords=[]
for label,ident,values in coord_specs:
 r=byid[ident];coords.append(dict(id='t373-coordinate-'+label,name=label,coordinate_type='Scoped exact mathematical invariants and guarded parameters',carrier=ident,coefficient='See exact receiver/source/domain/orientation guards',axes=[dict(name='named_invariant',labels=list(values))],values=values,exact=True,evidence=r['evidence'],guards=r['guards'],authority=r['authority_class'],semantic_executable=False,automatic_promotions=0))
cp='theory373-coordinate-delta-v2.jsonl';cr=freeze(cp,b''.join((atlas_canonical(r)+'\n').encode('ascii') for r in coords),raw=True);pc=read('theory373-coordinate-delta.json')
coord=freeze('theory373-coordinate-delta-v2.json',dict(schema='CoordinateRegistryAppendDelta-v1',parent_manifest=pin('theory373-coordinate-delta.json'),parent_delta=pc['jsonl'],parent_delta_sha256=pc['jsonl_sha256'],parent_count=pc['target_count'],new_count=len(coords),target_count=pc['target_count']+len(coords),jsonl=cp,jsonl_sha256=cr['sha256'],digest=digest(coords),records=coords,main_adjudicated=True,automatic_promotions=0))
cfg=copy.deepcopy(read('theory373-search-current-v1.json'));cfg.update(schema='Theory373CurrentSearch-v1',documentation_revision='theory373-v2',immutable_configuration='theory373-search-current-v2.json',immutable_manual='theory373-search-manual-v2.md',manual='theory373-search-manual-v2.md',status='Theory373 reviewed mathematical extension installed; full scope closure recorded separately.',closing_campaign_gate=pin('theory372-closure-v1.json'),current_written_atlas=atlas_ref,current_written_grammar=grammar_ref,current_written_coordinates=coord)
cfg['historical_theory372_recurrent_lanes']=cfg['recurrent_lanes'];cfg['recurrent_lanes']=dict(automatic_promotions=0,blind='campaign-code/theory373/blind/advisory-v1.json',conditioned='halo-deltas/theory373/manifest.json',corpus=['campaign-code/theory373/analytic/advisory-v1.json','campaign-code/theory373/geometry/advisory-v2.json','campaign-code/theory373/integral-history/finaladvisory-v1.json'],trajectory='campaign-code/theory373/trajectory/manifest-v1.json',closure_required=True)
cfg['reviewed_frontier']['manifest']=library_ref
cfg['closing_campaign_gate_is_historical']=True
cfg['local_debt_lifecycle']=pin('campaign-code/theory373/root/local-debt-lifecycle-v1.json')
cfg['local_debt_lifecycle_authority']='Documentary receiver-local lifecycle; historical record bytes retained, not an executable search filter or a broad-parent closure.'
freeze('theory373-search-current-v2.json',cfg);(ROOT/'search-current.json').write_bytes(data(cfg))
total=sum(len(read(e['records']['path'])['records']) for e in lib['libraries']);scoped=sum(read(e['records']['path'])['mathematical_results'] for e in lib['libraries']);pending=total-scoped
manual=(ROOT/'campaign-code/theory373/root/late-manual-input-v1.md').read_text().replace('{total}',str(total)).replace('{scoped}',str(scoped)).replace('{pending}',str(pending))
freeze('theory373-search-manual-v2.md',manual.encode(),raw=True);(ROOT/'search-manual.md').write_bytes(manual.encode())
report=freeze('theory373-scoped-math-publication-v2.json',dict(schema='Theory373ScopedMathematicsPublication-v1',root_admission=admission_ref,records=record_ref,search_library=library_ref,atlas=atlas_ref,grammar=grammar_ref,coordinates=coord,global_counts={c:len(target[c]) for c in cols},new_counts={c:len(add[c]) for c in cols},scoped_mathematical_records=len(written),pending_new_questions=len(records)-len(written),cumulative_reviewed_records=total,cumulative_scoped=scoped,cumulative_pending=pending,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0))
print(json.dumps(dict(status='PUBLISHED-SCOPED-MATH',records=len(records),publication=report,cumulative=total,automatic_promotions=0),indent=2))
