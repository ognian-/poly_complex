from pathlib import Path
exec(Path(__file__).with_name('make_records_v1.py').read_text().split('M={}')[0])
M=read(D/'mechanism-comparisons-v1.json')['mechanisms'];records=read(D/'proposed-records-v1.json')['records'];per={r['ordinal']:r['mechanism_ids']for r in records};opening=read('campaign-code/theory424/root/opening/analytic-portfolio-v1.json')
_uncached_pin=pin;pc={}
def pin(p):
 p=str(p)
 if p not in pc:pc[p]=_uncached_pin(p)
 return pc[p]
def refs(ms):return[ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+k)for k in ms]
def answer(ms):return' '.join(M[k]['new_receiver_local_result']for k in ms)
def debt(ms):return' '.join(M[k]['precise_missing_original_producer']for k in ms)
def read_scoped(v):
 ans=[]
 if isinstance(v,dict):
  for k in ['actual_current_consumer_passes','consumer_scoped_argument_must_be_read','actual_current_consumer_pass','current_qualified_discovery_question','current_qualified_next_test','current_missing_original_interface','primary_source_consumer_pass','all_primary_source_consumer_views']:
   w=v.get(k,[]);w=w if isinstance(w,list)else[w]
   for r in w:
    if isinstance(r,dict)and'manifest'in r and'json_pointer'in r:
     body=deref(r);ans.append(dict(ref=r,body_sha256=hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()))
 return ans
disc=[]
for x in opening['complete_current_discovery_consumers']:
 n=x['consumer_test_ordinal'];v=deref(x['complete_current_question']);disc.append(dict(discovery_id=x['discovery_id'],consumer_test_ordinal=n,exact_consumer_question=x['complete_current_question'],prior_actual_scoped_arguments_read=read_scoped(v),actual_changed_mechanism_passes=refs(per[n]),current_receiver_local_result=answer(per[n]),precise_missing_original_producer=debt(per[n]),remaining_exact_consumer_question=x['complete_current_question'],original_question_closed=False,independent_experiment_credit=0,automatic_promotions=0))
save('discovery-consumer-results-v1.json.gz',dict(schema='Theory424AnalyticDiscoveryConsumers-v1',rows=disc,exact_consumer_count=len(disc),automatic_promotions=0))
sources=[];sf=opening['complete_inputs']['source_consumer_probes']['path']
for i,x in enumerate(read(sf)['rows']):
 n=x['consumer_test_ordinal']
 if n in per:sources.append(dict(source_id=x['source_id'],source_kind=x['source_kind'],consumer_test_ordinal=n,complete_original_source_consumer=ref(sf,'/rows/'+str(i)),prior_scoped_source_arguments_read=read_scoped(x),current_receiver_comparisons=refs(per[n]),current_receiver_local_result=answer(per[n]),remaining_marked_source_receiver_input=debt(per[n]),source_specific_original_question_preserved=True,new_execution_is_family_scoped_not_per_source_row=True,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('source-action-results-v1.json',dict(schema='Theory424AnalyticSourceConsumers-v1',rows=sources,automatic_promotions=0))
discussion=[];df=opening['complete_inputs']['mandatory_discussion_consumer_results']['path']
for i,x in enumerate(read(df)['rows']):
 n=x['consumer_test_ordinal']
 if n in per:discussion.append(dict(persistent_question_id=x['persistent_question_id'],consumer_test_ordinal=n,full_original_question=x['full_original_question'],full_original_success_predicate=x['full_original_success_predicate'],prior_consumer_ref=ref(df,'/rows/'+str(i)),actual_current_consumer_pass=refs(per[n]),outcome=answer(per[n]),remaining=debt(per[n]),persistent_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('discussion-consumer-results-v1.json',dict(schema='Theory424AnalyticDiscussionConsumers-v1',rows=discussion,automatic_promotions=0))
qf=opening['complete_inputs']['mandatory_current_receiver_qualifications']['path'];qs=read(qf)['qualifications'];qr=[]
for i,q in enumerate(qs):qr.append(dict(index=i,record_id=q.get('record_id',q.get('id')),full_current_qualification=ref(qf,f'/qualifications/{i}'),body_sha256=hashlib.sha256(json.dumps(q,sort_keys=True).encode()).hexdigest(),current_statement_retained=q.get('current_statement'),current_guards_retained=q.get('current_guards'),current_qualification_overrides_historical_prose=True,new_experiment_credit=0,automatic_promotions=0))
save('current-qualification-consumers-v1.json',dict(schema='Theory424AnalyticQualificationConsumers-v1',rows=qr,count=len(qr),automatic_promotions=0))
questions=[]
for k,m in M.items():questions.append(dict(id=f't424-analytic-{k}-original-interface',consumer_test_ordinals=[n for n in per if k in per[n]],completed_scoped_input=m['new_receiver_local_result'],question=m['precise_missing_original_producer'],next_exact_test=m['precise_missing_original_producer'],completion_test='Supply or obstruct the named actual original interface with every original guard; local success does not close the broader parent.',question_status='pending',evidence=m['evidence'],reopening_conditions=['Actual original marking, domain, state, source law or clock changes.','New source mechanism supplies the exact receiver map.'],automatic_promotions=0))
save('new-discovery-questions-v1.json',dict(schema='Theory424AnalyticNewQuestions-v1',questions=questions,automatic_promotions=0))
# Literal joins retain exact oldcompletionpredicates; peers are filled only from current424records.
bf=opening['literal_binding_obligations']['exact_binding_manifest']['path'];bs=read(bf)['rows'];peer={}
for role in (['root','geometry','integral-history','runtime'] if '--include-current-peers' in __import__('sys').argv else []):
 p=Path('campaign-code/theory424')/role/'proposed-records-v1.json'
 if p.exists():
  for j,r in enumerate(read(p)['records']):peer[r['ordinal']]=dict(ref=ref(p,f'/records/{j}'),body=r)
special={x['current_array_index']:x for x in opening['literal_binding_obligations']['peer_only_owned_bindings']};lit=[];pending=[]
for i in opening['literal_binding_obligations']['mandatory_literal_binding_indices']:
 x=bs[i];ns=x.get('current_changed_producer_test_ordinals',[]);ms=list(dict.fromkeys(k for n in ns if n in per for k in per[n]));ps=[n for n in ns if n not in per]
 if i in special:ps=special[i]['current_producer_test_ordinals']
 available=[n for n in ps if n in peer];missing=[n for n in ps if n not in peer]
 if missing:pending.append(dict(binding_index=i,missing_current_producer_test_ordinals=missing))
 lit.append(dict(binding_index=x.get('binding_index',i),current_array_index=i,commitment_id=x['commitment_id'],facet_id=x['facet_id'],full_literal_question_guard_completion_ref=ref(bf,'/rows/'+str(i)),original_question=x['original_question'],original_completion_test=x['original_completion_test'],current_completed_scoped_inputs_retained=x.get('current_completed_scoped_inputs',[]),current_changed_comparisons=refs(ms),actual_current_peer_passes=[peer[n]['ref']for n in available],peer_statement_and_exact_guard_comparisons=[dict(ordinal=n,actual_statement=peer[n]['body']['statement'],actual_remaining=peer[n]['body']['remaining_operand'],comparison='This current producer is applied only to its declared receiver; the literal original completion predicate above remains required.')for n in available],pending_peer_test_ordinals=missing,peer_only_owned=i in special,current_receiver_local_result=answer(ms),current_exact_residual=debt(ms),original_parent_completion_retained=True,broader_parent_closed=False,facet_closed=False,independent_experiment_per_binding=False,root_substantive_adjudication_required=True,automatic_promotions=0))
save('literal-results-v1.json.gz',dict(schema='Theory424AnalyticLiteralComparisons-v1',rows=lit,mandatory_count=len(lit),owned_indices=opening['literal_binding_obligations']['owned_literal_binding_indices'],watched_indices=opening['literal_binding_obligations']['watched_literal_binding_indices'],peer_only_owned_bindings=opening['literal_binding_obligations']['peer_only_owned_bindings'],pending_peer_producer_joins=pending,whole_binding_closed=0,automatic_promotions=0))
save('peer-only-owned-results-v1.json',dict(schema='Theory424AnalyticPeerOnlyOwned-v1',rows=[x for x in lit if x['peer_only_owned']],count=len(special),automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory424AnalyticCoverage-v1',status='PENDING-CURRENT-PEER-JOINS'if pending else'PASS-COVERAGE-ROOT-MATHEMATICS-REVIEW-REQUIRED',tests=len(records),test_ordinals=list(per),literal_comparisons=len(lit),peer_only_owned=len(special),pending_peer_joins=len(pending),discovery_consumers=len(disc),source_consumers=len(sources),discussion_consumers=len(discussion),current_qualifications=len(qr),automatic_promotions=0,independent_experiment_per_consumer=False,whole_binding_closed=0))
print('OWN COVERAGE',len(records),len(lit),len(disc),len(sources),'pendingpeer',len(pending))
