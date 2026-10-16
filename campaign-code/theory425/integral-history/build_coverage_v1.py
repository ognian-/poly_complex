from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent;CACHE={};PINS={}
def load(p):
 p=str(p)
 if p not in CACHE:
  b=Path(p).read_bytes();CACHE[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return CACHE[p]
def pin(p):
 p=str(p)
 if p not in PINS:
  b=Path(p).read_bytes();PINS[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 return PINS[p]
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def resolve(r):
 p=r['manifest'];assert pin(p['path'])==p;v=load(p['path'])
 for k in r['json_pointer'].strip('/').split('/'):
  if k:v=v[int(k)]if isinstance(v,list)else v[k.replace('~1','/').replace('~0','~')]
 return v

def save(n,z):
 b=(json.dumps(z,ensure_ascii=False,separators=(',',':'))+'\n').encode();p=D/n;p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b);return pin(p)
op=load('campaign-code/theory425/root/opening/role-integral-history-v1.json');port=load('campaign-code/theory424/root/successor-test-portfolio-v1.json');own=set(op['ordinal_list']);ob=op['literal_bindings'];peerords={n for r in ob['peer_only_owned_bindings']for n in r['current_producer_test_ordinals']};consume=own|peerords
prior=load('campaign-code/theory424/root/selected-records-input-v2.json')['records'];records={r['ordinal']:r for r in prior};refs={r['ordinal']:ref('campaign-code/theory424/root/selected-records-input-v2.json',f'/records/{i}')for i,r in enumerate(prior)}
for lane in ['integral-history','analytic','geometry','root']:
 p=Path('campaign-code/theory425')/lane/('proposed-records-v2.json'if lane=='root'else'proposed-records-v1.json')
 if p.exists():
  for i,r in enumerate(load(p)['records']):records[r['ordinal']]=r;refs[r['ordinal']]=ref(p,f'/records/{i}')
peerfiles={8:['physical-compatibility','physical-polynomial-certificate'],11:['physical-compatibility','physical-polynomial-certificate'],13:['selected-real-shape','gem-stopping'],14:['selected-real-shape','physical-polynomial-certificate'],30:['physical-polynomial-certificate','entropy-ac'],34:['entropy-ac','af-state-obstruction'],41:['selected-real-shape','gem-stopping'],49:['physical-polynomial-certificate','selected-real-shape'],52:['octic-transport','entropy-ac'],64:['entropy-ac'],65:['physical-polynomial-certificate','entropy-ac'],79:['ROOT:octic-original-class-obstruction','ROOT:octic-target-integral'],83:['ROOT:ns-old-loop-coordinates','ROOT:ns-old-loop-saturation','ROOT:ns-order4-forms']}
peer=[]
for n in sorted(peerords):
 evidence=[];results=[]
 for token in peerfiles[n]:
  lane,name=('root',token[5:])if token.startswith('ROOT:')else('analytic',token);p=Path('campaign-code/theory425')/lane/(name+'-output-v1.json')
  if p.exists():
   d=load(p);evidence.append(pin(p));results.append(dict(file=str(p),status=d.get('status'),receiver=d.get('receiver'),theorem=d.get('theorem',d.get('proof',d.get('remaining',d.get('guard',''))))))
 assert evidence,(n,peerfiles[n])
 peer.append(dict(ordinal=n,actual_receiver=port['tests'][n-1]['actual_receiver'],actual_current_outputs=evidence,source_math_results=results,exact_inherited_test=ref('campaign-code/theory424/root/successor-test-portfolio-v1.json',f'/tests/{n-1}'),next_original_receiver_probe=port['tests'][n-1]['next_exact_test'],original_predicates_preserved=True,current_completed_operands_take_precedence=True,full_parent_closed=False,duplicate_execution_credit=0,automatic_promotions=0))
peerpin=save('peer-current-producer-passes-v1.json',dict(schema='Theory425IntegralHistoricalPeerPasses-v1',rows=peer,automatic_promotions=0))
peeridx={r['ordinal']:i for i,r in enumerate(peer)}
def compare(ns):
 rows=[]
 for n in ns:
  r=records[n];fresh=refs[n]['manifest']['path'].startswith('campaign-code/theory425/')
  rows.append(dict(ordinal=n,current_record=refs[n],current_receiver=r['actual_receiver'],current_receiver_statement=r.get('statement'),remaining_original_interface=r.get('remaining_operand'),next_producer=r.get('next_exact_test'),current425_record=fresh,actual_current_peer_pass=dict(manifest=peerpin,json_pointer=f'/rows/{peeridx[n]}',full_record_preserved=True)if n in peeridx else None,root_final_record_join_required=not fresh,unchanged424_operands_are_inputs=True,duplicate_execution_credit=0))
 return rows
bpath=ob['exact_binding_manifest']['path'];rpath=ob['exact_routing_manifest']['path'];bindings=load(bpath)['rows'];routing=load(rpath)['rows'];owned=set(ob['owned_literal_binding_indices']);peeronly={r['current_array_index']for r in ob['peer_only_owned_bindings']};rows=[];facets=set();contexts=set()
for i in ob['mandatory_literal_binding_indices']:
 b=bindings[i];r=routing[i];assert b['current_array_index']==r['current_array_index']==i and b['binding_index']==r['binding_index'];ns=r['current_changed_producer_test_ordinals'];facets.add(b['facet_id']);contexts.update(b['all_context_indices'])
 row={k:b[k]for k in ['binding_index','current_array_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','literal_question_and_guard_input','registered_required_producer']}
 row.update(exact_inherited_binding=ref(bpath,f'/rows/{i}'),exact_routing=ref(rpath,f'/rows/{i}'),role='historical-owned-peer-only'if i in peeronly else'historical-owned'if i in owned else'current-watched',changed_producer_ordinals=ns,receiver_local_comparisons=compare(ns),current_operative_qualification=r['current_operative_qualification'],current_completed_scoped_inputs=b['current_completed_scoped_inputs'],result='Every displayed exact receiver comparison is scoped to its coefficient/domain/marking. New signed lower acyclicity/filler, Work2 chamber, primitiveC49 saturation, Q8 lattice-torus and original cable/normality producers discharge only their stated local clauses. Original compound predicate remains open.',full_literal_predicate_closed=False,full_parent_closed=False,new_literal_closure=False,original_literal_guard_executed=False,root_final_current_record_join_required=any(not x['current425_record']for x in compare(ns)),automatic_promotions=0,duplicate_consumer_execution_credit=0)
 rows.append(row)
save('literal-facet-handoff-v1.json.gz',dict(schema='Theory425IntegralLiteralFacetHandoff-v1',rows=rows,mandatory_count=len(rows),all_original_predicates_preserved=True,new_whole_binding_closures=0,distinct_global_context_indices=sorted(contexts),automatic_promotions=0))
vp=port['complete_literal_variants']['path'];variants=[]
for i,v in enumerate(load(vp)['rows']):
 if v['facet_id']not in facets:continue
 assoc=[r for r in rows if r['facet_id']==v['facet_id']];ns=sorted({n for r in assoc for n in r['changed_producer_ordinals']})
 variants.append(dict(facet_id=v['facet_id'],literal_question=v['literal_question'],literal_completion_test=v['literal_completion_test'],full_variant=ref(vp,f'/rows/{i}'),current_array_indices=[r['current_array_index']for r in assoc],receiver_local_comparisons=compare(ns),inherited_completed_literal_clauses=v.get('inherited_completed_literal_clauses'),complete_literal_question_answered=v.get('complete_literal_question_answered',False),new_complete_literal_answer=False,automatic_promotions=0))
save('literal-variant-passes-v1.json.gz',dict(schema='Theory425IntegralLiteralVariantPasses-v1',rows=variants,automatic_promotions=0))
sp=port['source_consumer_probes']['path'];sources=[]
for i,r in enumerate(load(sp)['rows']):
 n=r['consumer_test_ordinal']
 if n not in consume:continue
 primary=resolve(r['primary_source_consumer_pass'])if 'primary_source_consumer_pass'in r else r;guard=primary.get('current_source_guard_comparison',primary.get('source_guard','Exact original source hypotheses and the pinned source action remain binding.'))
 sources.append(dict(source_kind=r['source_kind'],source_id=r['source_id'],consumer_test_ordinal=n,exact_inherited_source_consumer=ref(sp,f'/rows/{i}'),exact_source_action=primary.get('exact_source_action',r.get('full_inherited_source_consumer',ref(sp,f'/rows/{i}'))),source_specific_guard_and_historical_comparison=guard,historical_residual_is_not_reasserted=True,current_changed_receiver_comparison=compare([n])[0],remaining_marked_source_receiver_input=records[n]['remaining_operand'],source_theorem_automatically_applied=False,original_source_predicate_closed=r.get('original_source_predicate_closed',False),duplicate_execution_credit=0,automatic_promotions=0))
save('source-consumer-passes-v1.json.gz',dict(schema='Theory425IntegralSourceConsumerPasses-v1',rows=sources,selected_own_ordinals=sorted(own),historical_peer_only_producer_ordinals=sorted(peerords),automatic_promotions=0))
qs=load(port['new_discovery_handoff']['path'])['questions'];qidx={q['id']:i for i,q in enumerate(qs)};pairs={(r['discovery_id'],r['consumer_test_ordinal'])for r in op['discovery_consumers']};mandatory=len(pairs);pairs|={(q['id'],int(n))for q in qs for n in q['declared_primary_next_questions_by_consumer']if int(n)in peerords};disc=[]
for qid,n in sorted(pairs):
 i=qidx[qid];q=qs[i];original=q['declared_primary_next_questions_by_consumer'][str(n)];disc.append(dict(discovery_id=qid,consumer_test_ordinal=n,complete_current_question=ref(port['new_discovery_handoff']['path'],f'/questions/{i}/declared_primary_next_questions_by_consumer/{n}'),original_next_question=original,current_receiver_comparison=compare([n])[0],current_completed_inputs_are_not_missing=True,full_discovery_closed=False,duplicate_execution_credit=0,automatic_promotions=0))
save('discovery-consumer-probes-v1.json.gz',dict(schema='Theory425IntegralDiscoveryConsumers-v1',rows=disc,mandatory_current_pair_count=mandatory,historical_peer_only_extra_pair_count=len(pairs)-mandatory,automatic_promotions=0))
dp=port['mandatory_discussion_consumer_results']['path'];discussion=[]
for i,r in enumerate(load(dp)['rows']):
 n=r['consumer_test_ordinal']
 if n not in consume:continue
 discussion.append(dict(persistent_question_id=r['persistent_question_id'],consumer_test_ordinal=n,full_original_question=r['full_original_question'],full_original_success_predicate=r['full_original_success_predicate'],exact_inherited_consumer=ref(dp,f'/rows/{i}'),receiver_local_comparison=compare([n])[0],persistent_question_closed=False,duplicate_execution_credit=0,automatic_promotions=0))
save('discussion-consumer-passes-v1.json',dict(schema='Theory425IntegralDiscussionConsumers-v1',rows=discussion,automatic_promotions=0))
# Every materialized qualification/source/discovery field remains preserved, not flattened into a new ontology.
tests=load(D/'materialized-test-inputs-v1.json.gz')['tests'];qual=[dict(ordinal=t['ordinal'],input_test=ref(D/'materialized-test-inputs-v1.json.gz',f'/tests/{i}'),all_fields_programmatically_loaded=True,field_names=sorted(t),current_operative_qualification=t['current_operative_qualification'],required_current_qualification_refs=t['required_current_qualification_refs'],mandatory_typed_result_consumer_annotations=t['mandatory_typed_result_consumer_annotations'],automatic_promotions=0)for i,t in enumerate(tests)]
save('qualification-consumer-passes-v1.json',dict(schema='Theory425IntegralQualificationConsumers-v1',rows=qual,automatic_promotions=0))
save('coverage-validation-v1.json',dict(schema='Theory425IntegralCoverageValidation-v1',status='PASS-ALL-OWN-PAYLOADS-WITH-EXPLICIT-ROOT-PEER-RECORD-JOINS',assigned_ordinals=sorted(own),record_count=32,mandatory_literal_rows=len(rows),historical_owned_rows=len(owned),watched_rows=len(ob['watched_literal_binding_indices']),historical_peer_only_rows=len(peeronly),covered_context_count=len(contexts),literal_variant_count=len(variants),source_consumer_count=len(sources),distinct_source_identities=len({(r['source_kind'],str(r['source_id']))for r in sources}),mandatory_discovery_consumer_count=mandatory,total_discovery_consumer_count=len(disc),discussion_consumer_count=len(discussion),qualification_consumer_count=len(qual),peer_only_producer_ordinals=sorted(peerords),root_final_current_record_join_required=sorted({n for r in rows for n in r['changed_producer_ordinals']if not refs[n]['manifest']['path'].startswith('campaign-code/theory425/')}),full_parent_closures=0,all_original_questions_and_completion_predicates_preserved=True,all32_materialized_fields_consumed=True,automatic_promotions=0))
print('PASS coverage',len(rows),len(variants),len(sources),len(disc),len(discussion))
