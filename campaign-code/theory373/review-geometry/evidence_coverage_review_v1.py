"""Independent lossless evidence coverage check; not substantive closure approval."""
import json,gzip,pathlib,hashlib,runpy,collections,datetime
P=pathlib.Path(__file__).parent;G=P.parent/'geometry'
def load(p):
 p=pathlib.Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def canonical(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def digest(v):return hashlib.sha256(canonical(v)).hexdigest()
checked={};fail=[]
def checkpin(x):
 p=pathlib.Path(x['path']);b=p.read_bytes();actual={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
 if actual!={k:x[k]for k in actual}:fail.append({'pin':x,'actual':actual})
 checked[str(p)]=actual
seal=load(G/'seal-v2.json');supp=load(G/'supplement-seal-v1.json')
for x in seal['artifacts']+[seal['advisory'],seal['qualification']]+supp['supplements']+[supp['base_seal'],supp['base_advisory']]:checkpin(x)
assert not fail
ad=runpy.run_path('campaign-code/theory373/continuity-prep/read_inventory_v1.py')['lane_payload']('geometry')
q=load(G/'questions-before-constructor-v1.json');passes=load(G/'complete-receiver-passes-v1.json.gz')['passes'];actions=load(G/'complete-literal-source-action-passes-v1.json')['rows']
assert len(ad['incidences'])==len(passes)==496 and len(ad['source_actions'])==len(actions)==12
qb={v['id']:v for v in q['queries']};contexts=0
for i,(b,r)in enumerate(zip(ad['incidences'],passes)):
 c=b['current_context'];o=b['original_operative_row'];z=qb['binding-'+str(i)]
 assert r['binding_index']==i and r['full_original_binding_hash']==digest(b)
 assert r['complete_context_refs']==b['all_context_refs']
 assert r['current_context_hash']==digest(c)
 assert r['literal_current_operand']==c['current_remaining_operand']==z['question']
 assert r['literal_guards']==c.get('literal_registered_guards',o['guards'])==z['guards']
 assert not r['local_or_broad_parent_closed']and r['original_completion_tests_preserved']
 assert r['remaining_operand_after']==c['current_remaining_operand']
 contexts+=len(b['all_context_refs'])
for i,(a,r)in enumerate(zip(ad['source_actions'],actions)):
 assert q['literal_actions'][i]==a
 assert r['full_literal_action_and_all_fields']['canonical_sha256']==digest(a)
 assert r['full_original_action_ref']==a['full_action_ref']
 assert not r['broader_parent_closed']and r['literal_source_action_unchanged']
written=[json.loads(s)for s in (G/'actual-written-queries-v1.jsonl').read_text().splitlines()]
assert len(written)==len(qb)==514
chunks=0;long=0;maxlen=0
for r in written:
 z=qb[r['id']];s=z['question']if isinstance(z['question'],str)else canonical(z['question']).decode()
 assert ''.join(r['lossless_chunks'])==s and hashlib.sha256(s.encode()).hexdigest()==r['question_sha256']
 assert len(r['query_results'])==len(r['lossless_chunks'])
 chunks+=len(r['query_results']);long+=len(r['query_results'])>1
 for chunk,result in zip(r['lossless_chunks'],r['query_results']):
  assert result['automatic_promotions']==0 and 'full_eligible_order'in result
  maxlen=max(maxlen,len(chunk))
assert(chunks,long,maxlen)==(526,12,4000)
source_reads=load(G/'primary-source-reads-before-constructor-v1.json.gz');catalog=load(G/'source-catalog-v1.json.gz');orders=load(G/'all-source-orders-before-constructor-v1.json.gz')
record_count=len(catalog['records']);assert record_count==17638+1479
primary_use=set();unavailable_use=set()
sourcehash={}
for r in source_reads['reads']:
 p=pathlib.Path(r['source']['path'])
 if str(p)not in sourcehash:
  b=p.read_bytes();sourcehash[str(p)]=hashlib.sha256(b).hexdigest()
 assert sourcehash[str(p)]==r['source']['sha256']
 b=p.read_bytes();encoding='latin1'if r['encoding'].startswith('latin1')else'utf8'
 text=b.decode(encoding).splitlines();assert r['literal_lines']==text[r['start_line']-1:r['end_line']]
 for u in r['uses']:primary_use.add((u['question_id'],u['source_catalog_index']))
for r in source_reads['unavailable']:
 for u in r['uses']:unavailable_use.add((u['question_id'],u['source_catalog_index']))
selected=0;poolsets={r['library']:set(r['indices'])for r in catalog['pools']}
for r in orders['query_results']:
 assert r['question_id']in qb
 pool=next(z for z in catalog['pools']if z['library']==r['library'])
 assert len(r['full_eligible_order'])<=pool['total_records']
 assert all(ci in poolsets[r['library']]for ci,score in r['full_eligible_order'])
 for ci in r['selected_record_indices']:
  assert (r['question_id'],ci)in(primary_use|unavailable_use);selected+=1
original=load(G/'literal-action-native-source-reads-v1.json.gz')
assert len(original['actual_primary_reads'])==32 and len(original['actual_resolved_source_cards'])==14
for r in original['actual_primary_reads']:
 p=pathlib.Path(r['source']['path']);b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['source']['sha256']==r['expected_sha256']
 assert r['literal_lines']==p.read_text(errors='replace').splitlines()[r['start_line']-1:r['end_line']]
results={'schema':'Theory373GeometryIndependentEvidenceCoverageReview-v1','status':'PASS-LOSSLESS-RECORD-COVERAGE-NOT-SUBSTANTIVE-CLOSURE','pins_checked':len(checked),'frozen_bindings':496,'literal_actions':12,'context_occurrences':contexts,'unique_facet_ids':len({r['facet_id']for r in passes}),'frozen_questions':514,'actual_written_queries':chunks,'long_actions_chunked':long,'largest_chunk_characters':maxlen,'literal_join_is_combined_written_ranking':False,'physical_source_pool_records':record_count,'full_physical_source_orders':len(orders['query_results']),'selected_physical_source_proposals':selected,'primary_read_ranges':len(source_reads['reads']),'original_literal_action_primary_ranges':32,'original_literal_source_cards':14,'family_probe_counts':dict(collections.Counter(r['actual_new_probe_family']for r in passes)),'substantive_closure_certified':False,'automatic_promotions':0,'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(P/'evidence-coverage-checks-v1.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
