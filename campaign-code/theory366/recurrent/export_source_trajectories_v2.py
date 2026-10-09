#!/usr/bin/env python3
"""Export complete frozen Source episodes, preserving all branches without replay.

This exporter does not instantiate Source, invoke a proof checker, manufacture
negative labels, or convert source recipes into native actions. Full payloads
remain addressed by their original content hashes and complete context pointers.
"""
from __future__ import annotations
import argparse,collections,datetime,gzip,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'campaign-code/theory366/recurrent'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def read(p):
 p=ROOT/p if not Path(p).is_absolute() else Path(p)
 return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else p.open())
def pin(p):
 p=ROOT/p if not Path(p).is_absolute() else Path(p);b=p.read_bytes()
 return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def checked_pin(p):
 actual=pin(p['path']);assert actual['sha256']==p['sha256'] and actual['bytes']==p['bytes'],p['path'];return actual
def write(p,x,compressed=False):
 if p.exists():raise FileExistsError(p)
 b=json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False).encode()+b'\n'
 p.write_bytes(gzip.compress(b,mtime=0) if compressed else b)
 return pin(p)
def pointer(o,s):
 for k in s.lstrip('/').split('/'):
  k=k.replace('~1','/').replace('~0','~');o=o[int(k)] if isinstance(o,list) else o[k]
 return o
def source_actions(q):
 rows=[]
 for library in (q.get('literature_candidates') or {}).get('libraries',[]):
  for m in (library.get('mechanisms') or {}).get('matches',[]):
   rows.append({'operation':'source-scoped-recipe','collection':library['library'],'mechanism_id':m.get('mechanism_id'),'paper_id':m.get('paper_id'),'guards':m.get('guards',[]),'inputs':m.get('inputs',[]),'outputs':m.get('outputs',[]),'source_claim':m.get('source_claim'),'source_ancestry':m.get('anchors',[]),'authority':m.get('authority'),'composable':m.get('composable'),'receiver_inputs_supplied':m.get('input_objects_supplied',False),'native_binding':m.get('record_to_port_binding',False),'mathematical_result':None})
 for m in (q.get('reviewed_external_source_candidates') or {}).get('portfolio',[]):
  rows.append({'operation':'external-source-recipe','collection':m.get('collection'),'mechanism_id':m.get('id'),'paper_id':m.get('paper_id'),'guards':m.get('guards',[]),'inputs':[m.get('input_sort')],'outputs':[],'source_claim':m.get('operation'),'source_ancestry':[m.get('source_ref'),*m.get('selected_primary_anchors',[])],'authority':m.get('authority'),'composable':False,'receiver_inputs_supplied':False,'native_binding':m.get('executable',False),'mathematical_result':None})
 return rows

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--portfolio',default='campaign-code/theory366/discovery-prep/prospective-portfolio-v1.json');ap.add_argument('--run-dir',default='campaign-code/theory366/discovery-prep/runs/prospective-v1');ap.add_argument('--prefix',default='prospective');a=ap.parse_args()
 if not a.prefix.replace('-','').isalnum():raise ValueError('Simple bounded output prefix required')
 pf=read(a.portfolio);base=read('theory366-baseline.json');contexts=read(pf['complete_retained_contexts']['path']);checked_pin(pf['complete_retained_contexts'])
 run=ROOT/a.run_dir;assert run.is_relative_to(ROOT/'campaign-code/theory366')
 expected=pf['requests'];raw_paths={read(p)['frozen_proposal']['request_id']:p for p in (run/'queries').rglob('*.json.gz')}
 if set(raw_paths)!={r['request_id'] for r in expected}:raise ValueError('Complete actual frozen request coverage required; do not export missing outcomes as negatives')
 episodes=[];counts=collections.Counter();paper_count=collections.Counter();candidates=0;canonical_ids=[]
 for row in expected:
  p=raw_paths[row['request_id']];raw=read(p);recp=Path(str(p)[:-8]+'.receipt.json');rec=read(recp)
  assert raw['status']==rec['status']=='PASS' and raw['frozen_proposal']==row
  checked_pin(rec['raw']);assert rec['raw']['path']==str(p.relative_to(ROOT))
  assert rec['frozen_proposal_sha256']==digest(row) and raw['native_checker_calls']==rec['native_checker_calls']==0
  assert raw['branch'] in ('returned-full-portfolio','bounded-literal-intent-rejection')
  context=pointer(contexts,row['full_context']['json_pointer']);assert digest(context)==row['full_context']['record_canonical_sha256']
  q=raw.get('actual_query')or{};acts=source_actions(q);candidates+=len(acts)
  for act in acts:paper_count[act['paper_id']]+=1
  # The AST contains only actual retrieval, not a construction selected afterwards.
  ast={'op':'freeze-and-retrieve','question':row['query'],'source_api':row.get('supported_api'),'explicit_intent_arguments':row.get('explicit_intent_arguments'),'limit_per_arm':row['limit_per_arm'],'native_checker_budget':0,'branch':raw['branch']}
  canonical_id=digest(ast);canonical_ids.append(canonical_id);counts[raw['branch']]+=1
  state0={'typed_source':'FrozenInvestigationQuestion','typed_target':'SourceScopedCandidatePortfolio','question':row['query'],'explicit_intent_arguments':row.get('explicit_intent_arguments'),'full_original_context_canonical_sha256':row['full_context']['record_canonical_sha256'],'atlas':base['atlas'],'grammar':base['grammar'],'coordinates':base['coordinates'],'native_realization_debt':'Retrieval does not supply receiver-local mathematical inputs','checker_budget':0}
  state1={'input_state_hash':digest(state0),'actual_branch':raw['branch'],'full_actual_branch_canonical_sha256':digest(raw),'native_checker_calls':0,'mathematical_completion':None,'manual_adjudication':None}
  episodes.append({'schema':'AtlasTrajectory-v1','trajectory_id':'t366-'+canonical_id,'frozen_commit':base['repository_commit'],'campaign':'theory366','origin_class':'actual-public-Source-retrieval','canonical_family':'one-frozen-prospective-backend-campaign','atlas':base['atlas'],'grammar':base['grammar'],'coordinates':base['coordinates'],'benchmark':pin('campaign-code/theory366/blind/freeze-manifest-v1.json'),'environment':{'configuration':pf['baseline_configuration'],'backend':pf['baseline_backend'],'runner':pin('campaign-code/theory366/discovery-prep/run_portfolio.py')},'typed_source':state0['typed_source'],'typed_target':state0['typed_target'],'initially_visible_atlas_slice':'frozen complete configured Source backend; native execution budget zero','construction_AST':ast,'dependency_partial_order':[{'before':'freeze-question','after':'actual-retrieval'}],'steps':[{'action':'freeze-question','state_hash':digest(state0),'state':state0,'full_guards_and_variants':row['full_context']},{'action':'actual-public-Source-retrieval','state_hash':digest(state1),'state':state1,'advisory_candidates':acts,'checker_requests':[],'checker_results':[],'residual_AST':{'op':'receiver-local-investigation-required','literal_intent_guard_failure':raw.get('error')},'actual_branch_pin':pin(p),'actual_receipt_pin':pin(recp)}],'terminal_class':'not-explored','terminal_scope':'mathematical construction and receiver adjudication not supplied by this retrieval episode','authority_before':'frozen question','authority_after':'advisory source-scoped proposals only','blindness':{'blind_packet_frozen_before_retrieval':True,'blind_packet':pin('campaign-code/theory366/blind/freeze-manifest-v1.json')},'retrieval':True,'learned_policy':None,'decoding_budget':{'native_checker_calls':0,'per_arm_limit':row['limit_per_arm']},'manual_decision':None,'full_provenance':{'request_id':row['request_id'],'original_proposal':row,'complete_contexts':pf['complete_retained_contexts'],'full_context':row['full_context'],'parent_ids':row['target_parent_ids'],'actual_branch':pin(p),'actual_receipt':pin(recp)},'automatic_promotions':0,'training_eligible':False,'negative_label':None})
 dataset=write(OUT/f'{a.prefix}-canonical-trajectories-v1.json.gz',{'schema':'Theory366ProposalOnlyCanonicalDataset-v1','complete_portfolio':pin(a.portfolio),'episodes':episodes,'canonicalization':'sorted object keys; filenames and global addresses excluded from AST; no alpha-bound variables or coherence-certified commuting construction actions occur in these retrieval-only ASTs','automatic_promotions':0},True)
 report={'schema':'Theory366TrajectoryExportEvaluation-v1','status':'PASS','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exporter':pin('campaign-code/theory366/recurrent/export_source_trajectories_v2.py'),'dataset':dataset,'raw_actual_records':len(episodes),'canonical_records':len(set(canonical_ids)),'duplicate_quotient_size':len(episodes)-len(set(canonical_ids)),'action_steps':2*len(episodes),'retrieval_campaign_families':1,'distinct_retrieved_paper_metadata_ids':len(paper_count),'raw_advisory_mechanism_candidates':candidates,'branches':dict(counts),'all_actual_source_payloads_content_addressed':True,'all_original_full_contexts_preserved':True,'source_queries_replayed':0,'mathematical_families_adjudicated_in_this_export':0,'effective_independent_training_sample_size':0,'useful_partial_constructions':'not labelled from retrieval; requires distinct root-adjudicated mathematics','literal_rejections':'Exact intent/API guard branch only; not mathematical no-path or a negative label','holdouts':{'temporal':'not evaluated: no learned policy or adjudicated training set; future current pass remains a separate version-pinned episode','whole_lineage':'not evaluated: no learned policy or adjudicated training set; source ancestry and parent attachment retained for future whole-family split','masked_route':'not evaluated: retrieval-only state has no inhabited native route'},'hostile_abstention':'API/literal branch fully retained; no learned hostile benchmark metric claimed','equal_checker_budget':{'native_checker_calls':0,'learned_policy_calls':0,'symbolic_constructor_calls':0,'comparison':'no policy comparison run; do not infer gains from candidate count'},'leakage_audit':{'model_features_emitted':False,'model_training_run':False,'claim_numbers_workIDs_successor_filenames_verdicts_retained_only_as_provenance':True,'generated_companions_are_independent_examples':False,'campaign_family_grouping_required':True,'unknown_outcomes_as_negatives':False},'model_card':{'model':None,'weights':None,'ranking_only':False,'trained':False,'inference_run':False,'readiness_gate_open':False,'return_conditioned_training':False,'reinforcement_training':False,'reason':'No independent adjudicated training examples or holdout gains; ESS = 0 for the exported retrieval proposals'},'automatic_promotions':0}
 rp=write(OUT/f'{a.prefix}-trajectory-evaluation-v1.json',report)
 print(json.dumps({'report':rp,'records':len(episodes),'branches':dict(counts),'training_ESS':0}))
if __name__=='__main__':main()
