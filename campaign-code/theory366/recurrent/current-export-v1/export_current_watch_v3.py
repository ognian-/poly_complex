#!/usr/bin/env python3
"""Export and evaluate frozen actual current branches without replay or promotion.

Semantic visibility is measured separately for inherited questions, new-facet
self-description, and explicit external addresses. It is not construction success.
"""
from __future__ import annotations
from pathlib import Path
import argparse,collections,datetime,gzip,hashlib,json,re,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pathlib import Path
from export_source_trajectories_v2 import source_actions
ROOT=Path(__file__).resolve().parents[4];OUT=ROOT/'campaign-code/theory366/recurrent/current-export-v1'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def read(p):
 p=ROOT/p if not Path(p).is_absolute() else Path(p);return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else p.open())
def pin(p):
 p=ROOT/p if not Path(p).is_absolute() else Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def checked_pin(ref):
 got=pin(ref['path']);assert got['bytes']==ref['bytes'] and got['sha256']==ref['sha256'],ref['path'];return got
def write(n,d,compressed=False):
 p=OUT/n
 if p.exists():raise FileExistsError(p)
 b=json.dumps(d,sort_keys=True,indent=2,ensure_ascii=False).encode()+b'\n';p.write_bytes(gzip.compress(b,mtime=0) if compressed else b);return pin(p)
def pointer(d,s):
 for t in s.lstrip('/').split('/'):
  t=t.replace('~1','/').replace('~0','~');d=d[int(t)] if isinstance(d,list) else d[t]
 return d
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--partial',action='store_true');ap.add_argument('--prefix',default='current');ap.add_argument('--frozen-commit');ap.add_argument('--run',default='campaign-code/theory366/postchange/current-v3');args=ap.parse_args()
 if not args.partial and (not args.frozen_commit or not re.fullmatch(r'[0-9a-f]{40}',args.frozen_commit)):raise ValueError('Actual root installed-current-Source commit hash required')
 if not args.prefix.replace('-','').isalnum():raise ValueError('Simple bounded output prefix required')
 run=(ROOT/args.run).resolve()
 if not run.is_relative_to(ROOT/'campaign-code/theory366/postchange') or run.name not in ('current-v2','current-v3'):raise ValueError('Pinned current watch run path required')
 freeze=read(run/'freeze.json');requests=freeze['requests'];book=read('theory366-discovery-candidates-v1.json');facets={f['facet_id']:f for f in book['facets']};contracts=read('theory366-mechanism-contracts-v1.json');contract_names={c['name'] for c in contracts['contracts']};config=read(freeze['configuration']['path']);cache={}
 for key in ('configuration','manual','publication','adjudication','scope','runner'):checked_pin(freeze[key])
 ref_rows=[];queries=[]
 for i,row in enumerate(requests):
  recp=run/f'queries/{i:03d}.receipt.json'
  if not recp.exists():
   if args.partial:continue
   raise ValueError('All final actual branches required; unexamined outcome is not negative')
  rec=read(recp);rawp=ROOT/rec['raw']['path'];raw=read(rawp);checked_pin(rec['raw']);assert rec['raw']==pin(rawp) and raw['request']==row and rec['id']==row['id'] and raw['source_query_branch_captured'] and rec['source_query_branch_captured']
  assert rec['native_checker_calls']==0 and rec['automatic_promotions']==0
  assert rec['status'] in ('returned-full-portfolio','bounded-literal-intent-rejection')
  if row.get('watch_query_qualification'):
   repair=read(row['watch_query_qualification']['path']);checked_pin(row['watch_query_qualification']);assert repair['original_rejected_query']==row['original_proposed_watch_query'] and repair['qualified_semantic_query']==row['query'] and repair['full_original_question_and_guards_unchanged'] and repair['automatic_promotions']==0
  ref=row['full_context'];mref=ref.get('manifest',ref);checked_pin(mref)
  if mref['path'] not in cache:cache[mref['path']]=read(mref['path'])
  ctx=cache[mref['path']]
  if 'json_pointer' in ref:
   full=pointer(ctx,ref['json_pointer']);assert digest(full)==ref['record_canonical_sha256']
  elif row['kind']=='new-facet':full=next(f for f in ctx['facets'] if f['facet_id']==row['id'].removeprefix('new-facet.'))
  elif row['kind']=='external-source':full={'full_pinned_sourcecard_record':mref,'matching_cards':[c for c in ctx['cards'] if c['paper_id']==row['query']]}
  else:raise ValueError('Unknown context representation')
  result=raw['result'];assert (result is not None)==(rec['status']=='returned-full-portfolio')
  if row.get('exact_original_question'):
   exact=raw['exact_context']['rows'];assert len(exact)==1 and exact[0]['commitment_id']==row['id'][7:] and exact[0]['question']==row['query']
  if result:
   assert result['automatic_promotions']==0 and result['current_root_adjudication']=='theory366-commitment-adjudication-v1.json'
   assert result['reviewed_receiver_mechanisms']['native_checker_calls']==0 and result['reviewed_receiver_mechanisms']['native_input_inferred'] is False and result['reviewed_receiver_mechanisms']['recipes_execute_during_retrieval'] is False
  queries.append((row,raw,rec,pin(rawp),pin(recp),full));ref_rows.append(rec)
 if not args.partial:
  final=read(run/'receipt.json');assert final['status']=='PASS' and final['request_count']==240==len(queries) and final['requests']==ref_rows and final['uncaptured_branches']==0 and final['native_checker_calls']==0 and final['freeze']==pin(run/'freeze.json')
 else:final=None
 def actual_instance(rawref):
  path=rawref['path']
  if '/current-v3/' in path:return 3
  if '/current-v2/' in path:return 2
  if path.startswith('campaign-code/theory366/postchange/queries/'):return 1
  raise ValueError('Unknown actual current Source raw provenance: '+path)
 def instance_freeze(rawref):
  number=actual_instance(rawref);path='campaign-code/theory366/postchange/'
  if number>1:path+='current-v'+str(number)+'/'
  return pin(path+'freeze.json')
 instances=collections.Counter(actual_instance(rawref)for _,_,_,rawref,_,_ in queries)
 if final and run.name=='current-v3':
  assert dict(instances)=={1:14,2:193,3:33} and final['continued_same_version_checkpoint_queries']==207 and final['fresh_calls_this_instance']==33 and final['actual_current_Source_instances']==3
  for refs in ('prior_query_validation_rejections','prior_preverification_guard_rejections'):
   for ref in final[refs]:checked_pin(ref)
  checked_pin(final['repaired_new_facet_watch_query'])
 kinds=collections.Counter();branches=collections.Counter();source_keys=collections.Counter();visibility=[];episodes=[];seen_names=set();old_mechanism_names=set();source_papers=set();retrievalcandidatecount=0;newqueries=[]
 for row,raw,rec,rawref,recref,full in queries:
  kinds[row['kind']]+=1;branches[rec['status']]+=1;r=raw['result']or{};source_keys.update(r.keys());mechs=(r.get('reviewed_receiver_mechanisms')or{}).get('portfolio',[]);names=[m['name'] for m in mechs];assert set(names)<=contract_names
  seen_names.update(names);old=row['kind']not in ('new-facet','external-source')
  if old:old_mechanism_names.update(names)
  expected={fid for fid,f in facets.items() if set(row['parents'])&set(f['parents'])}&contract_names
  related=set(names)&expected
  meta=(r.get('metadata')or{}).get('portfolio',[]);meta_names={m['id'] for m in meta if m.get('id')in contract_names};meta_related=meta_names&expected
  # These are semantic term searches, not hidden expected-ID selectors. Self-
  # descriptions/addressed queries are held out of the unforced old-scope metric.
  mention_ids=[fid for fid in contract_names if fid in row['query'] or fid.replace('-',' ') in row['query']]
  vis={'request_id':row['id'],'kind':row['kind'],'actual_query':row['query'],'actual_raw':rawref,'inherited_semantic_watch':old,'self_description_or_explicit_address':not old,'explicit_current_facet_name_mentions':mention_ids,'forced_expected_ID_argument':False,'source_api':'live.source.query(question, limit=4)','returned_current_written_names':names,'parent_attached_expected_names':sorted(expected),'related_current_written_names':sorted(related),'global_metadata_top4_exact_current_written_names':sorted(meta_names),'related_global_metadata_top4_names':sorted(meta_related),'relation_test':'Shared root parent attachment only; not proof of applicability, construction, or independence','native_checker_calls':0,'source_scoped_guarded_recipes_remain_unexecuted':True};visibility.append(vis)
  if row['kind']=='new-facet':
   wanted=row['id'].removeprefix('new-facet.');newqueries.append({'request_id':row['id'],'is_written_contract':wanted in contract_names,'own_named_contract_returned':wanted in names,'returned_names':names,'self_description_visibility_only':True,'no_discovery_or_holdout_gain_claimed':True})
  candidates=source_actions(r);candidates.extend({'operation':'root-reviewed-written-recipe','collection':'reviewed_receiver_mechanisms','mechanism_id':m['id'],'paper_id':None,'guards':m['guards'],'inputs':[m['input_sort']],'outputs':[m['output_sort']],'source_claim':m.get('text'),'source_ancestry':[m.get('root_written_proof')],'authority':'root-scoped written technique; no automatic applicability','composable':False,'receiver_inputs_supplied':False,'native_binding':False,'mathematical_result':None}for m in mechs)
  retrievalcandidatecount+=len(candidates);source_papers.update(c['paper_id']for c in candidates if c.get('paper_id'))
  ast={'op':'frozen-current-source-watch','question':row['query'],'limit_per_arm':4,'native_checker_budget':0,'branch':rec['status'],'native_realization_debt':'Source-visible written recipes require actual local receiver inputs; retrieval executes none'}
  s0={'typed_source':'VersionPinnedInvestigationQuestion','typed_target':'GuardedSourceScopedPortfolio','question':row['query'],'full_original_context_canonical_sha256':digest(full),'atlas':pin(config['data']['atlas']),'grammar':pin(config['data']['grammar']),'coordinates':pin(config['data']['coordinates']),'checker_budget':0}
  s1={'initial_state_hash':digest(s0),'actual_branch':rec['status'],'full_source_branch_canonical_sha256':digest(raw),'construction_attempted':False,'manual_mathematical_decision':None}
  episodes.append({'schema':'AtlasTrajectory-v1','trajectory_id':'t366-current-'+digest(ast),'frozen_commit':args.frozen_commit,'campaign':'theory366','origin_class':'actual-public-current-Source-watch','canonical_family':'one-frozen-current-backend-campaign','atlas':s0['atlas'],'grammar':s0['grammar'],'coordinates':s0['coordinates'],'benchmark':pin('campaign-code/theory366/blind/freeze-manifest-v1.json'),'environment':{'configuration':freeze['configuration'],'manual':freeze['manual'],'runner':freeze['runner'],'backend':config['backend'],'Sourcefreeze':pin(run/'freeze.json')},'typed_source':s0['typed_source'],'typed_target':s0['typed_target'],'initially_visible_atlas_slice':'actual full configured current Source view; all independent arms retained; native checkerbudget0','construction_AST':ast,'dependency_partial_order':[{'before':'freeze-current-question-and-version','after':'actual-current-Source-retrieval'}],'steps':[{'action':'freeze-current-question-and-version','state_hash':digest(s0),'state':s0,'full_retained_context_ref':row['full_context'],'full_retained_record_canonical_sha256':digest(full)},{'action':'actual-current-Source-retrieval','state_hash':digest(s1),'state':s1,'advisory_candidates':candidates,'checker_requests':[],'checker_results':[],'residual_AST':{'op':'receiver-local-investigation-still-required','literal_intent_guard':raw.get('error')},'actual_payload':rawref,'actual_receipt':recref}],'terminal_class':'not-explored','terminal_scope':'No construction was attempted by the Source watch; no missing or rejected branch is labelled mathematical impossibility','authority_before':'frozen parent/facet/source watch','authority_after':'guarded advisory source portfolio','blindness':{'new_math_already_adjudicated':True,'first_origin_discovery_claimed':False,'new_facet_self_description_separated':row['kind']=='new-facet'},'retrieval':True,'learned_policy':None,'decoding_budget':{'native_checker_calls':0,'per_arm_review_limit':4},'manual_decision':None,'full_provenance':{'frozen_request':row,'full_retained_context':row['full_context'],'full_retained_record_canonical_sha256':digest(full),'actual_payload':rawref,'actual_receipt':recref,'source_arm_keys':list(r),'checkpoint_continuation':rec.get('checkpoint_continuation'),'actual_source_instance':actual_instance(rawref),'original_source_instance_freeze':instance_freeze(rawref),'full_original_query_repair_record':{'original_proposed_watch_query':row.get('original_proposed_watch_query'),'qualification':row.get('watch_query_qualification')}if row.get('watch_query_qualification')else None},'automatic_promotions':0,'training_eligible':False,'negative_label':None})
 oldvis=[v for v in visibility if v['inherited_semantic_watch']];applicable=[v for v in oldvis if v['parent_attached_expected_names']]
 metrics={'actual_inherited_queries':len(oldvis),'old_queries_with_any_current_written_recipe':sum(bool(v['returned_current_written_names'])for v in oldvis),'old_queries_with_any_parent_attached_written_recipe':sum(bool(v['related_current_written_names'])for v in oldvis),'old_queries_with_parent_attached_written_contract_expected':len(applicable),'distinct_written_contracts_exposed_on_inherited_semantic_queries':len(old_mechanism_names),'unforced_current_written_names':sorted(old_mechanism_names),'old_queries_containing_current_facet_name':sum(bool(v['explicit_current_facet_name_mentions'])for v in oldvis),'current_semantic_arm_related_hits':sum(bool(v['related_current_written_names'])for v in applicable),'global_metadata_arm_related_exactfacet_hits':sum(bool(v['related_global_metadata_top4_names'])for v in applicable),'equal_checker_budget':{'current_written_arm':0,'global_metadata_arm':0,'review_cap_each':4,'comparison':'Within actual same-query current results; catalogues differ. Related-hit is shared root parent attachment, not route validity or proof. This is a symbolic visibility comparison, not learned-policy/constructor efficacy.'}}
 dataset=write(args.prefix+'-canonical-trajectories-v1.json.gz',{'schema':'Theory366CurrentProposalOnlyDataset-v1','complete':not args.partial,'freeze':pin(run/'freeze.json'),'receipt':pin(run/'receipt.json')if final else None,'episodes':episodes,'all_actual_branch_payloads_content_addressed':True,'native_checker_calls':0,'automatic_promotions':0},True)
 visref=write(args.prefix+'-semantic-visibility-v1.json',{'schema':'Theory366ActualSemanticVisibility-v1','complete':not args.partial,'freeze':pin(run/'freeze.json'),'rows':visibility,'new_facet_self_description_rows':newqueries,'metrics':metrics,'zero_forced_expected_ID_arguments':True,'automatic_promotions':0})
 report={'schema':'Theory366ActualCurrentExportEvaluation-v1','status':'PASS_COMPLETE'if final else'PARTIAL_ACTUAL_CAPTURE_ONLY','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exporter':pin('campaign-code/theory366/recurrent/current-export-v1/export_current_watch_v3.py'),'dataset':dataset,'visibility':visref,'frozen_commit':args.frozen_commit,'original_closed_instance_guard_rejection':pin('campaign-code/theory366/postchange/failed-instance-v1.json'),'actual_current_Source_instances':len(instances),'unique_actual_query_counts_by_original_instance':dict(instances),'completed_prior_instance_queries_retained_without_replay':sum(n for i,n in instances.items()if i<3),'fresh_current_queries_in_final_instance':instances[3], 'root_final_receipt':pin(run/'receipt.json')if final else None,'root_completion_qualification':{k:v for k,v in(final or{}).items()if k not in('requests',)},'query_repair_policy':'Original full named watch/guards remain pinned; any concise compiled query and rejection are separately preserved by root. Never counted as an unforced original question.','expected_frozen_requests':240,'actual_exported_requests':len(episodes),'requests_not_yet_examined':240-len(episodes),'kind_counts':dict(kinds),'branches':dict(branches),'observed_source_arm_keys_and_counts':dict(source_keys),'all_completed_full_source_branches_preserved':True,'all_original_full_question_facet_contexts_preserved':True,'raw_advisory_candidates':retrievalcandidatecount,'distinct_retrieved_source_paper_metadata_ids':len(source_papers),'unforced_semantic_visibility':metrics,'self_description_or_addressed_queries':{'new_facets':kinds['new-facet'],'external_version_addresses':kinds['external-source'],'self_description_expected_written_contract_visible':sum(n['own_named_contract_returned']for n in newqueries),'self_description_written_contract_requests':sum(n['is_written_contract']for n in newqueries),'interpretation':'Addressed visibility never contributes to unforced discovery or learned holdout gain.'},'canonical_records':len({digest(e['construction_AST'])for e in episodes}),'retrieval_campaign_families':1,'effective_independent_training_sample_size':0,'useful_partial_construction_metric':'Not labelled from retrieval. Separately exported20opaque root-admitted written proof document families are mathematically useful partial results, not machine-action training examples.','hostile_abstention':'Actual literal rejection branches preserved if returned; no learned hostile score asserted. Existing native sentinel and fresh proof controls are separate evidence.','holdouts':{'temporal':'Current postchange watch is a pinned temporal visibility slice; no trained model/heldout truth metric. Prospective/current captures differ by published data and capability, not model policy.','whole_lineage':'Full parent attachments/source ancestry retained; no lineage holdout efficacy evaluation without independent replayable trajectories.','self_lookup_leakage':'New-facet name/self-description and external explicit IDs excluded from inherited semantic metric.'},'leakage_audit':{'model_features_emitted':False,'learned_model':None,'model_training':False,'unknown_outcomes_used_as_negative_labels':False,'generated_companions_independent_examples':False,'automatic_truth_labels_from_retrieval':False},'readiness_gate':{'effective_independent_training_samples':0,'temporal_or_whole_lineage_learned_gain':None,'supervised_training':False,'return_conditioned_training':False,'reinforcement_training':False,'gate_open':False},'new_Source_instances':0,'query_replays':0,'native_checker_calls':0,'automatic_promotions':0,'creative_mathematical_discoveries_inferred_from_ranking':False,'new_commitments_suggested':[]}
 print(write(args.prefix+'-export-evaluation-v1.json',report))
if __name__=='__main__':main()
