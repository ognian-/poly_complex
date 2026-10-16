"""Current root receiver comparisons. Propagation is zero research credit."""
import json,gzip,hashlib
from pathlib import Path
P=Path('campaign-code/theory425/root');cache={}
def read(p):
 b=Path(p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def pin(p):
 p=str(p)
 if p not in cache:
  b=Path(p).read_bytes();cache[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 return cache[p]
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
def save(p,x):
 s=json.dumps(x,ensure_ascii=False,indent=1)+'\n';assert not p.exists()or p.read_text()==s;p.parent.mkdir(exist_ok=True);p.write_text(s)
rp=P/'proposed-records-v1.json';rs=read(rp)['records'];records={r['ordinal']:r for r in rs};refs={r['ordinal']:ref(rp,f'/records/{i}')for i,r in enumerate(rs)}
counts={}
for role,sub,ns in [('root-marking','marking',[83,88,89]),('root-octic','octic',[77,79])]:
 op=P/'opening'/f'role-{role}-v1.json';o=read(op);ci=read(P/'opening/inventory-v1.json')['complete_inputs'];rows=[]
 for q in o['discovery_consumers']:
  n=q['consumer_test_ordinal'];r=records[n]
  rows.append(dict(discovery_id=q['discovery_id'],consumer_test_ordinal=n,exact_original_consumer=q['complete_current_question'],current_actual_receiver_pass=refs[n],changed_producer=refs[n],new_receiver_local_probe=r['statement'],remaining_original_receiver_input=r['remaining_operand'],original_predicate_and_guards_retained=True,full_original_discovery_closed=False,independent_execution_credit=0,automatic_promotions=0))
 save(P/sub/'discovery-consumer-probes-v1.json',dict(schema='Theory425RootDiscoveryConsumers-v1',rows=rows,automatic_promotions=0))
 sp=ci['source_consumer_probes']['path'];sources=[]
 # Retain each distinct source's entire application/hypothesis context. The
 # current receiver result supplies only its explicit subclause, never a
 # theorem transfer inferred from source identity or lexical proximity.
 for i,s in enumerate(read(sp)['rows']):
  n=s['consumer_test_ordinal']
  if n not in ns:continue
  r=records[n]
  sources.append(dict(consumer_test_ordinal=n,source_id=s['source_id'],exact_original_source_consumer=ref(sp,f'/rows/{i}'),current_actual_receiver_pass=refs[n],changed_producer=refs[n],new_receiver_local_probe=r['statement'],remaining_marked_source_receiver_input=r['remaining_operand'],source_specific_guard='The entire source-specific original application, assumptions and required interface remain in the pinned original consumer. The current geometry supplies only the stated geometric-loop, original-class obstruction or localized coefficient operand; it does not remove geometric cochain, Chow, integral marking, polarization or functoriality obligations.',original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
 save(P/sub/'source-consumer-probes-v1.json',dict(schema='Theory425RootSourceConsumers-v1',rows=sources,automatic_promotions=0))
 bp=o['literal_bindings']['exact_binding_manifest']['path'];bindings=read(bp)['rows'];watch=[]
 facet={'t403-discussion-geometric-cochain-comparison':83,'t404-discussion-k3-eight-section-conic-realization':88,'t404-discussion-k3-original-marking-finite-matrix':89,'t403-discussion-fold-signed-representatives':79,'t403-discussion-octic-v1-effective-cycles':77}
 for i in o['literal_bindings']['mandatory_literal_binding_indices']:
  b=bindings[i];n=facet[b['facet_id']];r=records[n]
  watch.append(dict(**{k:b[k]for k in ['commitment_id','facet_id','binding_index','current_array_index','all_context_indices']},exact_literal_binding=ref(bp,f'/rows/{i}'),consumer_test_ordinal=n,current_producer_records=[refs[n]],new_receiver_local_probe=r['statement'],remaining_original_receiver_input=r['remaining_operand'],full_original_binding_closed=False,independent_execution_credit=0,automatic_promotions=0))
 dp=ci['mandatory_discussion_consumer_results']['path'];discussion=[]
 for i,q in enumerate(read(dp)['rows']):
  n=q['consumer_test_ordinal']
  if n in ns:
   r=records[n];discussion.append(dict(exact_inherited_discussion=ref(dp,f'/rows/{i}'),consumer_test_ordinal=n,current_actual_receiver_pass=refs[n],new_receiver_local_probe=r['statement'],remaining_original_receiver_input=r['remaining_operand'],persistent_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
 save(P/sub/'discussion-consumer-results-v1.json',dict(schema='Theory425RootDiscussionConsumers-v1',rows=discussion,automatic_promotions=0))
 c=dict(tests=len(ns),source_consumers=len(sources),discovery_consumers=len(rows),discovery_groups=len({r['discovery_id']for r in rows}),watched_producer_bindings=len(watch),discussion_consumers=len(discussion));counts[role]=c
 save(P/sub/'consumer-handoff-v1.json',dict(schema='Theory425RootConsumerHandoff-v1',owned_literal_bindings=[],watched_producer_passes=watch,counts=c,opening_role=pin(op),automatic_promotions=0,original_questions_preserved=True,qualification='Receiver-local comparisons share the current candidate mathematical families; independent review and root adoption are pending. Propagation has no independent execution credit. Complete original predicates remain pending; current supplied clauses are not reasserted as missing.'))
print(json.dumps(counts))
