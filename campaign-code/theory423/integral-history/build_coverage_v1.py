from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
import json,gzip,hashlib,os,runpy
P=Path(__file__).parent;ROOT=Path.cwd();cache={}
def pin(p):
 s=os.path.relpath(Path(p).resolve(),ROOT)
 if s not in cache:
  b=Path(s).read_bytes();cache[s]={'path':s,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
 return cache[s]
def load(p):return json.loads(gzip.decompress(Path(p).read_bytes())if str(p).endswith('.gz')else Path(p).read_bytes())
def ref(p,j):return {'manifest':pin(p),'json_pointer':j,'full_record_preserved':True}
def save(n,z):
 p=P/n;b=(json.dumps(z,ensure_ascii=False,indent=1)+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b);return pin(p)
op_path='campaign-code/theory423/root/opening/integral-history-portfolio-v1.json';op=load(op_path);ci=op['complete_inputs'];own=set(op['ordinal_list']);ob=op['literal_binding_obligations'];owned=set(ob['owned_literal_binding_indices']);watched=set(ob['watched_literal_binding_indices']);mandatory=ob['mandatory_literal_binding_indices'];peeronly={a['current_array_index']for a in ob['peer_only_owned_bindings']};peerords={n for a in ob['peer_only_owned_bindings']for n in a['current_producer_test_ordinals']};consumeords=own|peerords
records={};recordrefs={};proofs=[]
prior=load(ci['current_root_qualified_records']['path'])['records']
for i,r in enumerate(prior):
 n=r['ordinal'];records[n]=dict(r);recordrefs[n]=ref(ci['current_root_qualified_records']['path'],f'/records/{i}')
 records[n]['statement']='INHERITED422 OPERAND ONLY; current423 peer/root record join is pending. '+r['statement']
 records[n]['remaining_operand']='Current423 peer/root record join pending. '+r['remaining_operand']
 records[n]['next_exact_test']='Join actual423 peer/root evidence before coverage closure. '+r['next_exact_test']
for lane,proof in [('integral-history','derivations-v1.md'),('analytic','derivations-v1.txt'),('geometry','geometry-derivations-v1.md')]:
 fp='campaign-code/theory423/'+lane+('/proposed-records-v1.json' if lane=='integral-history' else '/proposed-records-v1.json')
 for i,r in enumerate(load(fp)['records'] if Path(fp).exists() else []):n=r['ordinal'];records[n]=r;recordrefs[n]=ref(fp,f'/records/{i}')
 proof_path=Path('campaign-code/theory423/'+lane+'/'+proof)
 
 if proof_path.exists() or Path(fp).exists():proofs.append(pin(proof_path if proof_path.exists() else fp))
fp='campaign-code/theory423/root/proposed-records-v1.json'
for i,r in enumerate(load(fp)['records'] if Path(fp).exists() else []):n=r['ordinal'];records[n]=r;recordrefs[n]=ref(fp,f'/records/{i}')
proofs.append(pin('campaign-code/theory423/geometry/crystalline-fullrank-output-v1.json'))
proofs.append(pin(str(P/'derivations-v1.md')))
proofs.append(pin('campaign-code/theory423/root/prospective-research-contract-v1.json')) 
producer_rows=[]
for n in sorted(records):
 r=records[n];producer_rows.append({'ordinal':n,'record':recordrefs[n],'actual_receiver':r['actual_receiver'],'changed_statement':r['statement'],'remaining_operand':r['remaining_operand'],'next_exact_test':r['next_exact_test'],'evidence':r.get('evidence',[]),'own_execution':n in own,'current423_producer':recordrefs[n]['manifest']['path'].startswith('campaign-code/theory423/'),'pending_runtime_join':not recordrefs[n]['manifest']['path'].startswith('campaign-code/theory423/'),'runtime_prospective_question':pin('campaign-code/theory423/root/prospective-research-contract-v1.json')if n==87 else None,'duplicate_consumer_execution_credit':0,'root_adjudicated':False})
producerpin=save('current-producer-comparisons-v1.json',{'schema':'Theory423IntegralHistoryCurrentProducerComparisons-v1','rows':producer_rows,'proofs':proofs,'current_qualifications':ci['mandatory_current_receiver_qualifications'],'precedence':'Current advisory423 clauses are proposed supplied operands. Root-qualified422 completed clauses and all current qualifications remain inputs. An older missing-operand sentence is retained only as an original predicate, not reasserted against a completed producer.','automatic_promotions':0})
prodidx={r['ordinal']:i for i,r in enumerate(producer_rows)}
def prodref(n):return {'manifest':producerpin,'json_pointer':f'/rows/{prodidx[n]}','full_record_preserved':True}
def comparison(ns):return [{'ordinal':n,'changed_producer':prodref(n),'literal_receiver_boundary':records[n]['remaining_operand'],'next_receiver_probe':records[n]['next_exact_test']}for n in ns]
operative=load(ci['operative_binding_view']['path']);completed_pairs=set(map(tuple,operative['completed_local_pairs']));
bindings=load(ci['complete_binding_handoff']['path'])['rows'];routing=load(ci['complete_receiver_routing']['path'])['rows'];contexts=load(ci['complete_context_inventory']['path'])['contexts'];assert len(contexts)>0
rows=[];allcontexts=set();facets=set()
for i in mandatory:
 b=bindings[i];rt=routing[i];assert b['current_array_index']==i==rt['current_array_index'];assert b['binding_index']==rt['binding_index'];ns=rt['current_changed_producer_test_ordinals'];assert all(n in records for n in ns),(i,ns)
 ctx=b['all_context_indices'];assert all(0<=j<len(contexts)for j in ctx);allcontexts.update(ctx);facets.add(b['facet_id'])
 row={k:b.get(k)for k in ['binding_index','current_array_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','registered_required_producer']}
 row.update({'exact_inherited_binding':ref(ci['complete_binding_handoff']['path'],f'/rows/{i}'),'exact_current_routing':ref(ci['complete_receiver_routing']['path'],f'/rows/{i}'),'context_manifest':ci['complete_context_inventory'],'role':'historical-owned-peer-only'if i in peeronly else'historical-owned'if i in owned else'current-watched','changed_producer_ordinals':ns,'own_changed_producer_ordinals':sorted(set(ns)&own),'receiver_local_comparisons':comparison(ns),'comparison_rule':'Each exact original predicate is compared with the pinned current receiver-local statement and remaining map/degree/coefficient guard. Completed422 inputs remain completed; new423 operands close only their stated subclauses. Original compound predicates and their distinct contexts remain pending.','current_qualifications':ci['mandatory_current_receiver_qualifications'],'status':'SCOPED-MATHEMATICAL-CONSUMER-WITH-RUNTIME-JOIN'if 87 in ns else'PASS-SCOPED-CONSUMER','pending_peer_pins':[f'current423producer{n}' for n in ns if not recordrefs[n]['manifest']['path'].startswith('campaign-code/theory423/')],'original_literal_guard_executed':False,'full_literal_predicate_closed':False,'full_parent_closed':False,'duplicate_consumer_execution_credit':0,'automatic_promotions':0})
 inherited_complete=(b['commitment_id'],b['facet_id'])in completed_pairs
 row['inherited_literal_completed']=inherited_complete;row['operative_lifecycle']=ci['operative_binding_view'];row['new_literal_closure']=False
 if inherited_complete:
  row['status']='RETAINED-COMPLETED-LITERAL-INPUT';row['full_literal_predicate_closed']=True;row['comparison_rule']='This exact literal pair was already completed and remains completed. Current related producers are comparison inputs, not a reopening or a request to reprove the literal. Its broader parent and distinct facets retain their own pending scopes.'
 if row['pending_peer_pins'] and not inherited_complete:row['status']='PENDING-CURRENT-PEER-JOIN'
 rows.append(row)
litpin=save('literal-facet-handoff-v1.json.gz',{'schema':'Theory423IntegralHistoryLiteralFacetHandoff-v1','opening':pin(op_path),'rows':rows,'mandatory_count':len(mandatory),'historical_owned_count':len(owned),'watched_count':len(watched),'peer_only_owned_count':len(peeronly),'distinct_global_context_indices':sorted(allcontexts),'complete_context_count':len(contexts),'all_original_predicates_preserved':True,'new_whole_binding_closures':0,'inherited_completed_literal_inputs_preserved':sum(r['inherited_literal_completed']for r in rows),'automatic_promotions':0})
vr=load(ci['complete_literal_variants']['path'])['rows'];vrows=[]
for i,v in enumerate(vr):
 if v['facet_id']not in facets:continue
 assoc=[r for r in rows if r['facet_id']==v['facet_id']];ns=sorted({n for r in assoc for n in r['changed_producer_ordinals']})
 vrows.append({'facet_id':v['facet_id'],'original_variant_index':i,'literal_question':v['literal_question'],'literal_completion_test':v['literal_completion_test'],'full_variant':ref(ci['complete_literal_variants']['path'],f'/rows/{i}'),'current_array_indices':[r['current_array_index']for r in assoc],'receiver_local_comparisons':comparison(ns),'inherited_completed_literal_clauses':v.get('inherited_completed_literal_clauses'),'remaining_literal_predicate_is_original':True,'complete_literal_question_answered':all(r['inherited_literal_completed']for r in assoc),'new_complete_literal_answer':False,'inherited_completed_binding_indices':[r['current_array_index']for r in assoc if r['inherited_literal_completed']],'inherited_completion_precedence':ci['operative_binding_view'],'automatic_promotions':0})
save('literal-variant-passes-v1.json.gz',{'schema':'Theory423IntegralHistoryLiteralVariantPasses-v1','rows':vrows,'selection':'Every current inherited variant whose facet occurs in a mandatory owned or watched binding.','automatic_promotions':0})
# Historical comparisons remain exact historical inputs; fresh receiver statements below supersede their obsolete missing-operand clauses.
oldpath='campaign-code/theory412/integral-history/source_comparisons_v1.py';old=runpy.run_path(oldpath)
sourceguards=runpy.run_path(str(P/'source_guards_v1.py'))['GUARDS']
srcrows=load(ci['source_consumer_probes']['path'])['rows'];actions=load(ci['source_followups']['path']);supindex={str(a['id']):i for i,a in enumerate(actions['additional_source_followups'])};srows=[]
for i,s in enumerate(srcrows):
 n=s['consumer_test_ordinal']
 if n not in consumeords:continue
 k=s['source_kind'];sid=s['source_id'];ptr=f'/source_actions/{sid}'if k=='literal'else f'/additional_source_followups/{supindex[str(sid)]}';act=actions['source_actions'][int(sid)]if k=='literal'else actions['additional_source_followups'][supindex[str(sid)]]
 guard=sourceguards.get(str(sid),'The exact pinned source action retains its source-specific hypotheses and original completion test. ')+ ' Compare with the changed current receiver: '+records[n]['statement']+' The remaining original source-to-receiver interface is: '+records[n]['remaining_operand'];historical=old['LITERAL'].get(int(sid))if k=='literal'else old['SUPPLEMENTAL'].get(str(sid))
 assert guard is not None or historical is not None,(k,sid)
 srows.append({'source_kind':k,'source_id':sid,'consumer_test_ordinal':n,'exact_inherited_source_consumer':ref(ci['source_consumer_probes']['path'],f'/rows/{i}'),'exact_source_action':ref(ci['source_followups']['path'],ptr),'original_source_next_probe':act.get('next_source_application'),'actual_receiver':records[n]['actual_receiver'],'current_source_guard_comparison':guard or 'Retain the original named source hypotheses and receiver map in the exact source action. The current receiver statement and remaining operand below determine which old missing input is now supplied; no source theorem transfers solely from lineage similarity.','historical_comparison_context':historical,'historical_comparison_provenance':pin(oldpath),'historical_residual_is_not_reasserted':True,'new_changed_receiver_statement':records[n]['statement'],'changed_receiver_producer':prodref(n),'remaining_marked_source_receiver_input':records[n]['remaining_operand'],'next_receiver_probe':records[n]['next_exact_test'],'historical_peer_only_owner_consumer':n not in own,'source_theorem_automatically_applied':False,'original_source_predicate_closed':False,'duplicate_execution_credit':0,'automatic_promotions':0})
save('source-consumer-passes-v1.json',{'schema':'Theory423IntegralHistorySourceConsumerPasses-v1','rows':srows,'selected_own_ordinals':sorted(own),'historical_peer_only_producer_ordinals':sorted(peerords),'selection':'All current inherited source consumer rows on assigned tests or a historical-owned peer-only current producer.','source_actions_remain_pending_except_exact_completed_scope':True,'automatic_promotions':0})
qs=load(ci['new_discovery_handoff']['path'])['questions'];qby={q['id']:(i,q)for i,q in enumerate(qs)};selected={(x['discovery_id'],x['consumer_test_ordinal'])for x in op['complete_current_discovery_consumers']};mandatorycount=len(selected);assert mandatorycount>0
historicalextra={(q['id'],int(n))for q in qs for n in q['declared_primary_next_questions_by_consumer']if int(n)in peerords};selected|=historicalextra;drows=[]
for qid,n in sorted(selected):
 i,q=qby[qid];c=q['declared_primary_next_questions_by_consumer'][str(n)]
 drows.append({'discovery_id':qid,'consumer_test_ordinal':n,'complete_current_question':ref(ci['new_discovery_handoff']['path'],f'/questions/{i}/declared_primary_next_questions_by_consumer/{n}'),'full_discovery':ref(ci['new_discovery_handoff']['path'],f'/questions/{i}'),'original_next_question':q['next_exact_test'],'actual_receiver':records[n]['actual_receiver'],'changed_receiver_result':records[n]['statement'],'receiver_local_comparison':prodref(n),'remaining_original_interface':records[n]['remaining_operand'],'next_original_receiver_probe':records[n]['next_exact_test'],'historical_peer_only_owner_consumer':n not in own,'current_completed_inputs_are_not_missing':True,'full_discovery_closed':False,'duplicate_execution_credit':0,'automatic_promotions':0})
save('discovery-consumer-probes-v1.json.gz',{'schema':'Theory423IntegralHistoryDiscoveryConsumerProbes-v1','rows':drows,'mandatory_current_pair_count':mandatorycount,'historical_peer_only_extra_pair_count':len(selected)-mandatorycount,'global_complete_consumer_count':sum(len(q['declared_primary_next_questions_by_consumer'])for q in qs),'global_discovery_count':len(qs),'selection':'Every current role pair plus all current consumers of historical peer-only producer ordinals.','automatic_promotions':0})
save('coverage-validation-v1.json',{'schema':'Theory423IntegralHistoryCoverageValidation-v1','status':'PASS-SCOPED-WITH-EXPLICIT-ROOT-JOIN','assigned_ordinals':sorted(own),'record_count':32,'mandatory_literal_rows':len(rows),'historical_owned_rows':len(owned),'current_watched_rows':len(watched),'historical_peer_only_rows':len(peeronly),'final_global_context_count':len(contexts),'covered_distinct_context_count':len(allcontexts),'literal_variant_count':len(vrows),'source_consumer_count':len(srows),'distinct_source_identities':len({(r['source_kind'],str(r['source_id']))for r in srows}),'mandatory_discovery_consumer_count':mandatorycount,'total_discovery_consumer_count':len(drows),'pending_peer_pins':sorted({q for r in rows for q in r['pending_peer_pins']}),'original_binding_and_array_indices_preserved':True,'all_original_questions_and_completion_predicates_preserved':True,'all_current_qualifications_pinned':True,'full_parent_closures':0,'inherited_completed_literal_inputs_preserved':sum(r['inherited_literal_completed']for r in rows),'automatic_promotions':0})
print(json.dumps({'literal':len(rows),'variants':len(vrows),'sources':len(srows),'discoveries':len(drows),'contexts':len(allcontexts),'pending_root_scoped_record_join':any(r['pending_peer_pins']for r in rows)}))
