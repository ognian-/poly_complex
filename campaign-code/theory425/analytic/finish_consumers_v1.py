"""Complete exact scoped consumer handoff; read current payloads without old-script execution."""
from make_records_v1 import *
M=read(D/'mechanism-comparisons-v1.json')['mechanisms'];records=read(D/'proposed-records-v1.json')['records'];per={r['ordinal']:r['mechanism_ids']for r in records};opening,tests=materialized();readmemo={}
def refs(ms):return[ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+k)for k in ms]
def answer(ms):return' '.join(M[k]['new_receiver_local_result']for k in ms)
def debt(ms):return' '.join(M[k]['precise_missing_original_producer']for k in ms)
def scoped_refs(v):
 if isinstance(v,dict):
  if 'manifest'in v and'json_pointer'in v:yield v
  else:
   for x in v.values():yield from scoped_refs(x)
 elif isinstance(v,list):
  for x in v:yield from scoped_refs(x)
def read_scoped(v):
 ans=[];seen=set()
 for r in scoped_refs(v):
  key=(r['manifest']['path'],r['json_pointer'])
  if key in seen:continue
  seen.add(key)
  if key not in readmemo:readmemo[key]=bodyhash(deref(r))
  ans.append(dict(ref=r,body_sha256=readmemo[key],actual_scoped_body_read=True))
 return ans
# Current operative qualifications override older historical statements.
qual=[];qpaths=set()
for t in tests.values():
 q=t['mandatory_current_receiver_qualifications'];assert pin(q['path'])['sha256']==q['sha256'];qpaths.add(q['path'])
for qf in sorted(qpaths):
 for i,q in enumerate(read(qf)['qualifications']):qual.append(dict(index=i,record_id=q.get('record_id',q.get('id')),full_current_qualification=ref(qf,f'/qualifications/{i}'),body_sha256=bodyhash(q),current_statement_retained=q.get('current_statement'),current_guards_retained=q.get('current_guards'),new_experiment_credit=0,automatic_promotions=0))
operative=[];verifiedpins={}
def pinwalk(v):
 if isinstance(v,dict):
  if 'path'in v and'sha256'in v:
   p=v['path'];assert pin(p)['sha256']==v['sha256'];verifiedpins[p]=pin(p)
   if p.endswith(('.json','.gz')):read(p)
  else:
   for w in v.values():pinwalk(w)
 elif isinstance(v,list):
  for w in v:pinwalk(w)
for n,t in tests.items():
 pinwalk(t['current_operative_qualification']);operative.append(dict(ordinal=n,full_operative_qualification=t['current_operative_qualification'],scoped_arguments_read=read_scoped(t['current_operative_qualification']),current_full_test_ref=t['source'],current_receiver_pass=ref(D/'proposed-records-v1.json',f'/records/{list(per).index(n)}')))
save('current-qualification-consumers-v1.json',dict(schema='Theory425AnalyticQualificationConsumers-v1',rows=qual,count=len(qual),operative_receiver_views=operative,verified_current_manifests=list(verifiedpins.values()),completed_current_operands_override_stale_missing_prose=True,automatic_promotions=0))
disc=[]
for x in opening['discovery_consumers']:
 n=x['consumer_test_ordinal'];v=deref(x['complete_current_question']);disc.append(dict(discovery_id=x['discovery_id'],consumer_test_ordinal=n,exact_consumer_question=x['complete_current_question'],prior_actual_scoped_arguments_read=read_scoped(v),completed_current_operand_retained=v.get('current_completed_operand'),actual_changed_mechanism_passes=refs(per[n]),current_receiver_local_result=answer(per[n]),precise_missing_original_producer=debt(per[n]),remaining_exact_consumer_question=x['complete_current_question'],original_question_closed=False,independent_experiment_credit=0,automatic_promotions=0))
save('discovery-consumer-results-v1.json.gz',dict(schema='Theory425AnalyticDiscoveryConsumers-v1',rows=disc,exact_consumer_count=len(disc),automatic_promotions=0))
sources=[]
for n,t in tests.items():
 for x in t['source_specific_consumer_followups']:
  r=x['current_result'];v=deref(r);assert v['consumer_test_ordinal']==n
  sources.append(dict(source_id=x['source_id'],source_kind=x['source_kind'],consumer_test_ordinal=n,complete_original_source_consumer=r,prior_scoped_source_arguments_read=read_scoped(v),current_receiver_comparisons=refs(per[n]),current_receiver_local_result=answer(per[n]),remaining_marked_source_receiver_input=debt(per[n]),source_specific_original_question_preserved=True,new_execution_is_family_scoped_not_per_source_row=True,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('source-action-results-v1.json.gz',dict(schema='Theory425AnalyticSourceConsumers-v1',rows=sources,automatic_promotions=0))
discussion=[]
for n,t in tests.items():
 for r in t['mandatory_discussion_consumer_followups']:
  v=deref(r);assert v['consumer_test_ordinal']==n
  discussion.append(dict(persistent_question_id=v['persistent_question_id'],consumer_test_ordinal=n,full_original_question=v['full_original_question'],full_original_success_predicate=v['full_original_success_predicate'],prior_consumer_ref=r,actual_prior_scoped_arguments_read=read_scoped(v),actual_current_consumer_pass=refs(per[n]),outcome=answer(per[n]),remaining=debt(per[n]),persistent_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('discussion-consumer-results-v1.json',dict(schema='Theory425AnalyticDiscussionConsumers-v1',rows=discussion,automatic_promotions=0))
# Current peers are advisory donors; unavailable producers remain explicit root-integration joins.
peer={};peerfiles=[]
for role,ver in [('root',2),('geometry',1),('integral-history',1),('runtime',1)]:
 p=Path('campaign-code/theory425')/role/f'proposed-records-v{ver}.json'
 if p.exists():
  peerfiles.append(pin(p))
  for j,r in enumerate(read(p)['records']):
   for n in r.get('test_ordinals',[r.get('ordinal')]):
    if n is not None:peer[n]=dict(ref=ref(p,f'/records/{j}'),body=r)
bindings=opening['literal_bindings'];bf=bindings['exact_binding_manifest']['path'];assert pin(bf)['sha256']==bindings['exact_binding_manifest']['sha256'];bs=read(bf)['rows'];special={x['current_array_index']:x for x in bindings['peer_only_owned_bindings']};lit=[];pending=[]
for i in bindings['mandatory_literal_binding_indices']:
 x=bs[i];ns=x.get('current_changed_producer_test_ordinals',[]);ms=list(dict.fromkeys(k for n in ns if n in per for k in per[n]));ps=[n for n in ns if n not in per]
 if i in special:ps=special[i]['current_producer_test_ordinals']
 available=[n for n in ps if n in peer];missing=[n for n in ps if n not in peer]
 if missing:pending.append(dict(binding_index=i,missing_current_producer_test_ordinals=missing))
 lit.append(dict(binding_index=x.get('binding_index',i),current_array_index=i,commitment_id=x['commitment_id'],facet_id=x['facet_id'],full_literal_question_guard_completion_ref=ref(bf,'/rows/'+str(i)),original_question=x['original_question'],original_completion_test=x['original_completion_test'],original_parent_completion_test=x.get('original_parent_completion_test'),current_completed_scoped_inputs_retained=x.get('current_completed_scoped_inputs',[]),prior_actual_scoped_arguments_read=read_scoped({k:x.get(k)for k in ['actual_primary_receiver_pass','all_current_receiver_views','current_completed_scoped_inputs','current_qualified_producers','full_current_coverage','literal_question_and_guard_input','receiver_local_comparison']}),current_changed_comparisons=refs(ms),actual_current_peer_passes=[peer[n]['ref']for n in available],peer_statement_and_exact_guard_comparisons=[dict(ordinal=n,actual_statement=peer[n]['body'].get('statement'),actual_remaining=peer[n]['body'].get('remaining_operand',peer[n]['body'].get('remaining')),comparison='Current producer is applied only to its declared receiver; the exact original predicate remains. Completed fixed operands are inputs; moving support, composition and original marking debt are separate.')for n in available],pending_peer_test_ordinals=missing,peer_only_owned=i in special,current_receiver_local_result=answer(ms),current_exact_residual=debt(ms),original_parent_completion_retained=True,broader_parent_closed=False,facet_closed=False,independent_experiment_per_binding=False,root_substantive_adjudication_required=True,automatic_promotions=0))
save('literal-results-v1.json.gz',dict(schema='Theory425AnalyticLiteralComparisons-v1',rows=lit,mandatory_count=len(lit),owned_indices=bindings['owned_literal_binding_indices'],watched_indices=bindings['watched_literal_binding_indices'],peer_only_owned_bindings=bindings['peer_only_owned_bindings'],current_peer_files=peerfiles,pending_peer_producer_joins=pending,whole_binding_closed=0,automatic_promotions=0))
save('peer-only-owned-results-v1.json.gz',dict(schema='Theory425AnalyticPeerOnlyOwned-v1',rows=[x for x in lit if x['peer_only_owned']],count=len(special),automatic_promotions=0))
# Full test bodies/old field sets are pinned, not copied as gigantic inherited arrays.
fields=[]
for n,t in tests.items():
 fields.append(dict(ordinal=n,full_inherited_test=opening['exact_test_occurrences'][list(per).index(n)]['exact_inherited_test'],all_materialized_field_names=sorted(t),materialized_body_sha256=bodyhash(t),required_current_qualification_refs_read=read_scoped(t['required_current_qualification_refs']),full_inherited_guards_read=read_scoped(t['full_inherited_question_and_guards_ref']),completed_literal_inputs_read=read_scoped(t['inherited_completed_literal_inputs_ref']),current_scoped_input_read=read_scoped(t['current_scoped_input_ref']),original_parent_closed=False))
save('full-test-payload-preservation-v1.json',dict(schema='Theory425AnalyticFullPayload-v1',rows=fields,automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory425AnalyticCoverage-v1',status='OWN-COVERAGE-COMPLETE-ROOT-PEER-JOINS-PENDING'if pending else'PASS-COVERAGE-ROOT-MATHEMATICS-REVIEW-REQUIRED',tests=len(records),test_ordinals=list(per),literal_comparisons=len(lit),owned_literals=len(bindings['owned_literal_binding_indices']),watched_literals=len(bindings['watched_literal_binding_indices']),peer_only_owned=len(special),pending_peer_joins=len(pending),discovery_consumers=len(disc),source_consumers=len(sources),discussion_consumers=len(discussion),current_qualifications=len(qual),current_operative_receiver_views=len(operative),actual_scoped_bodies_read=len(readmemo),automatic_promotions=0,independent_experiment_per_consumer=False,whole_binding_closed=0,root_requested_seal_without_waiting_for_other_peers=True))
print('OWN COVERAGE',len(records),len(lit),len(disc),len(sources),len(discussion),len(qual),'pendingpeer',len(pending),'scopedbodies',len(readmemo))
