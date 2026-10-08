#!/usr/bin/env python3
"""Late bounded recovery, scope, raw-evidence and closure integrity audit."""
import datetime,gzip,hashlib,json,shlex,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[4];O=Path(__file__).resolve().parent
cache={}
def raw(p):
 if p not in cache:cache[p]=(R/p).read_bytes()
 return cache[p]
def sha(p):return hashlib.sha256(raw(p)).hexdigest()
def read(p):return json.loads(raw(p))
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'))
def subset(a,b):return {canon(x)for x in a}<={canon(x)for x in b}
checks={};fail=[]
def check(n,t,d=None):
 checks[n]={'passed':bool(t),'detail':d}
 if not t:fail.append(n)
def refs(x,w='$'):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str)and isinstance(x.get('sha256'),str):yield w,x
  for k,v in x.items():yield from refs(v,w+'.'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):yield from refs(v,w+f'[{i}]')
refine=read('theory360-admission-evidence-refinement.json');historical={(x['original_proposed_ref']['path'],x['original_proposed_ref']['sha256']):x['physical_frozen_draft']['path']for x in refine['resolutions']}
def validpin(w,p):
 path=p['path']
 if '.historical_proposed_ref'in w:
  target=historical.get((path,p['sha256']));return target is not None and sha(target)==p['sha256']
 data=raw(path)
 if path=='discovery-frontier/commitments-v1.jsonl'and'bytes'in p:data=data[:p['bytes']]
 return hashlib.sha256(data).hexdigest()==p['sha256'] and ('bytes'not in p or len(data)==p['bytes'])
opening=read('campaign-code/theory360/execution-scope.json');successor=read('planning/after-theory360/scope-v1.json');executed=read('campaign-code/theory360/execution-scope-v2.json');adj=read('theory360-commitment-adjudication-v3.json');B={x['commitment_id']:x for x in opening['questions']};S={x['commitment_id']:x for x in successor['questions']};A={x['commitment_id']:x for x in adj['rows']}
check('complete-successor63-and-batches',len(S)==63 and set(S)==set(B)==set(A)==set(successor['carried_commitment_ids'])==set(successor['must_attempt_commitment_ids']) and set(S)=={cid for b in successor['execution_batches']for cid in b['commitment_ids']} and sum(len(b['commitment_ids'])for b in successor['execution_batches'])==63 and len(successor['execution_batches'])==9)
ledger=raw('discovery-frontier/commitments-v1.jsonl');events=[json.loads(x)for x in ledger.splitlines()];tail=events[292:];attempts={x['commitment_id']:x for x in tail if x['event']=='attempt'}
check('292-byteexact-prefix-plus64',len(events)==356 and hashlib.sha256(ledger[:opening['opening_prefix']['bytes']]).hexdigest()==opening['opening_prefix']['sha256'] and len(ledger[:opening['opening_prefix']['bytes']].splitlines())==292 and [x['sequence']for x in events]==list(range(1,357)) and len(tail)==64 and tail[0]['event']=='change'and len(attempts)==63 and all(x['event']=='attempt'for x in tail[1:]))
check('no-hidden-parent-closures',set(attempts)==set(S)and all(x['outcome']=='partial'and x['atlas_disposition']['actual_full_question_constructor']is False and x['automatic_promotions']==0 for x in attempts.values())and all(x['status']=='partial'for x in S.values())and adj['full_parent_closures']==0)
conservation_fail=[]
fields=['retained_facets','retained_guards','dependencies','watch_inputs','watch_lines','source_ids','source_context_refs','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets','new_facets_from_theory357','new_facets_from_theory358','new_facets_from_theory359','new_facets_from_theory360','local_evidence','integrated_local_advances']
for cid,b in B.items():
 s=S[cid];a=A[cid];at=attempts[cid]
 bad=[k for k in ['question','completion_test','original_registered_next_action','original_registration_sequence','lines']if b[k]!=s[k]]
 bad += [k for k in fields if not subset(b.get(k,[]),s.get(k,[]))]
 bad += ['root-'+k for k in ['retained_facets','retained_guards','dependencies','watch_inputs','watch_lines','source_ids','source_context_refs','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets','new_facets_from_theory360']if not subset(a.get(k,[]),s.get(k,[]))]
 if at['question_addressed']!=b['question']or at['completion_test_addressed']!=b['completion_test']or at['original_registered_next_action']!=b['original_registered_next_action']or at['next_action']!=s['next_action']:bad.append('attempt-original-scope')
 if s['historical_source_context_refs']!=b['source_context_refs']:bad.append('historical-source-context')
 if bad:conservation_fail.append({'commitment_id':cid,'fields':bad})
check('every-original-field-facet-source-watch-conserved',not conservation_fail,{'failures':conservation_fail})
queue=read('theory360-discovery-candidates.json');facets=queue['facets'];incidences=sum(len(x['parents'])for x in facets);missing=[]
for f in facets:
 for cid in f['parents']:
  s=S[cid];ids={x.get('facet_id')for k in ['accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets']for x in s.get(k,[])if isinstance(x,dict)}
  if f['facet_id']not in ids or not set(f.get('watch_inputs',[]))<=set(s['watch_inputs']):missing.append({'parent':cid,'facet':f['facet_id']})
check('17-facets137-parent-attachments-preserved',len(facets)==17 and incidences==137 and not missing and successor['new_discoveries']['new_facets']==17 and successor['new_discoveries']['existing_parent_attachments']==137,{'failures':missing})
manifest=read('discovery-frontier/manifest-v8.json');pointer=read('research-frontier-current.json');check('frontier-pointer-and-counts',manifest['event_count']==356 and manifest['questions']==78 and manifest['closed']==15 and manifest['pending']==63 and pointer['commitment_scope']==manifest['scope']and pointer['scope']==manifest['successor']and pointer['frontier_manifest']['path']=='discovery-frontier/manifest-v8.json'and pointer['operational_search']['path']=='theory360-search-current-v2.json'and manifest['scope']['path']=='planning/after-theory360/scope-v1.json')
check('execution-opening-context-preserved',executed['execution_status']=='executed'and executed['questions']==opening['questions']and executed['opening_prefix']==opening['opening_prefix']and executed['prospective_descriptor']['path']=='campaign-code/theory360/execution-scope.json'and successor['execution_status']=='prospective'and successor['opening_event_count']==356)
late_files=['planning/after-theory360/scope-v1.json','campaign-code/theory360/execution-scope-v2.json','discovery-frontier/manifest-v8.json','research-frontier-current.json','theory360-frontier-closure-inputs.json','halo-deltas/theory360/manifest.json','theory360-policy-lane.json','theory360-final-continuity.json'];pinbad=[];pin_count=0
for name in late_files:
 for w,p in refs(read(name)):
  pin_count+=1
  try:ok=validpin(w,p)
  except Exception as e:ok=False
  if not ok:pinbad.append({'document':name,'where':w,'path':p['path']})
check('late-current-and-historical-physical-references',not pinbad,{'references_checked':pin_count,'failures':pinbad})
rt='campaign-code/theory360/review/runtime/active/';q=read(rt+'original-questions-receipt.json');Q={x['commitment_id']:x for x in q['queries']};ctx={x['commitment_id']:x for x in read('theory360-question-context-v3.json')['rows']};rawbad=[]
for cid,row in Q.items():
 p=row['raw'];data=gzip.decompress(raw(p['path']));d=json.loads(data);s=d['source'];a=d['direct_adjudication'];context=s['retained_question_context']['rows']
 ok=validpin('$',p)and len(data)==p['uncompressed_bytes']and hashlib.sha256(data).hexdigest()==p['uncompressed_sha256']and d['original']==B[cid]and row['original_question']==B[cid]['question']and row['question_sha256']==hashlib.sha256(canon(B[cid]['question']).encode()).hexdigest()and context==[ctx[cid]]and set(B[cid]['source_ids'])<=set(context[0]['source_ids'])and a['question']==B[cid]['question']and a['native_checker_calls']==0 and a['query_executes_constructors']is False and a['native_input_inferred_from_question']is False and s['automatic_promotions']==0 and a['automatic_promotions']==0
 if not ok:rawbad.append(cid)
check('63-actual-original-query-raw-provenance',set(Q)==set(B)and len(Q)==63 and not rawbad and q['current_backend']=='theory360_live_search_current_v2'and q['native_checker_calls']==0 and q['full_parent_closure_claimed']is False,{'failures':rawbad})
# All current runtime compressed raw receipts: validate compressed and unpacked hashes without construction.
raw_refs={}
for p in(R/rt).glob('*.json'):
 for w,x in refs(json.loads(p.read_text())):
  if x['path'].endswith('.gz')and 'uncompressed_sha256'in x:raw_refs[x['path']]=x
bad=[]
for path,p in raw_refs.items():
 data=gzip.decompress(raw(path))
 if not validpin('$',p)or hashlib.sha256(data).hexdigest()!=p['uncompressed_sha256']or len(data)!=p['uncompressed_bytes']:bad.append(path)
check('all-active-compressed-receipts-byteexact',not bad,{'unique_raw_receipts':len(raw_refs),'failures':bad})
profiles=read(rt+'profiles-receipt.json');bad=[];profile_bindings={x['native_binding']['profile']:x['native_binding'] for x in read('campaign-code/theory360/native-profiles.json')['profiles']}
for p in profiles['profiles']:
 d=json.loads(gzip.decompress(raw(p['raw']['path'])))
 if d['profile']!=profile_bindings[p['profile']]or d['result']['status']!='constructed'or d['result']['checker_calls']!=1 or d['result']['certificate']is None or type(d['result']['automatic_promotions'])is not int or d['result']['automatic_promotions']!=0:bad.append(p['profile'])
check('ten-actual-native-profile-raws',len(profiles['profiles'])==10 and len(profiles['controls'])==30 and all(x['rejected']is True for x in profiles['controls'])and not bad and profiles['old_positive_constructors_executed']==0,{'failures':bad})
recipes=read(rt+'manual-recipes-receipt.json');manual=raw('theory360-search-manual-v2.md').decode();block=manual.split('```bash\n',1)[1].split('```',1)[0];commands=[shlex.split(x)for x in block.splitlines()if x.strip()]
check('nine-actual-documented-recipes',len(recipes['commands'])==9 and [x['argv']for x in recipes['commands']]==commands and all(x['exit_code']==0 for x in recipes['commands'])and recipes['manual_sha256']==sha('theory360-search-manual-v2.md'))
pol=read(rt+'current69-policy-receipt.json');lp=read('theory360-policy-lane.json');episodes=[e for x in pol['comparisons']for e in x['episodes']]
check('equal-budget-policy-and-family-authority',len(pol['comparisons'])==63 and len(episodes)==pol['equal_limit_episodes']==lp['equal_limit_episodes']==189 and all(e['rows_scanned_per_arm']==69 and e['checker_calls_per_arm']==0 and e['source_budget_per_arm']==0 for e in episodes)and pol['native_constructor_calls']==0 and pol['independent_training_effective_sample_size']==lp['independent_training_effective_sample_size']==0 and pol['learned_training']is False and lp['learned_training']is False and lp['new_canonical_actions']==10 and lp['mathematical_family_upper_bound']==5 and pol['first_origin_discovery_claimed']is False)
halo=read(rt+'conditioned-halo.json');hm=read('halo-deltas/theory360/manifest.json');check('four-client-unchanged-halo',len(halo['clients'])==len(hm['clients'])==4 and halo['hard_gates']==hm['standing_hard_gates']==15 and halo['global_targets']==hm['global_targets']==4 and halo['native_checker_calls']==hm['empty_input_sentinel_checker_calls']==0 and hm['standing_hard_discharges']==0 and all(x['hard_discharges']==0 and x['residual_before_sha256']==x['residual_after_sha256']and x['typed_trigger']is False for x in halo['clients'])and halo['current_interfaces']==hm['native_interface_count']==424 and halo['current_rules']==hm['native_rule_count']==412)
for name in ['final-coverage-receipt.json','final-closure-receipt.json','final-dependency-receipt.json','final-git-size-receipt.json']:
 r=read('campaign-code/theory360/'+name);check(name,r.get('status',r.get('result',{}).get('status'))=='PASS' and r.get('exit_code',0)==0)
fc=read('theory360-final-continuity.json');scopepass=[read(x['path'])for x in fc['passing_conservation']];check('final-conservation-diagnostic-resolved-explicitly',fc['mathematical_or_scope_semantics_changed']is False and fc['full_parent_closures']==0 and len(scopepass)==2 and all(x['failure_count']==0 and not x['failures'] for x in scopepass) and scopepass[0]['schema']=='Theory360IndependentAdjudicationConservation-v1' and scopepass[1]['status']=='PASS'and fc['passing_conservation'][0]['path'].endswith('adjudication-v2-conservation.json')and fc['passing_conservation'][1]['path'].endswith('final-successor-conservation-v1.json'))
f=read('campaign-code/theory360/review/runtime/active-v2-freeze-v1.json');bad=[p['path']for p in f['pins']if not validpin('$',p)];check('4384-active-freeze-pins-still-fixed',len(f['pins'])==4384 and not bad,{'failures':bad})
check('current-v2-documents-still-fixed',raw('search-current.json')==raw('theory360-search-current-v2.json')and raw('search-manual.md')==raw('theory360-search-manual-v2.md'))
# Check every current campaign file, including previously committed mathematical checkpoints.
paths=set()
for args in [['git','diff','--name-only','045a79f11a5de10629a403546ed8ba54b96fc17d','HEAD','-z'],['git','ls-files','--modified','--others','--exclude-standard','-z']]:
 paths.update(p.decode()for p in subprocess.check_output(args,cwd=R).split(b'\0')if p)
sizes=[{'path':p,'bytes':(R/p).stat().st_size}for p in paths if(R/p).is_file()];big=[x for x in sizes if x['bytes']>=100*1024*1024];check('entire-current-campaign-under100MiB',not big,{'files':len(sizes),'largest':sorted(sizes,key=lambda x:-x['bytes'])[:10],'failures':big})
synth=raw('theory360-synthesis.md').decode();roadmap=raw('global-relation-complex-roadmap.md').decode();check('synthesis-and-roadmap-version-scope',all(x in synth for x in ['93 nodes','308 relations','25 grammar','69 manual bindings','81 identities','62 physical paths','137','index 729','3^73','full questions remain partial','theory360-final-continuity.json'])and 'Theory360'in roadmap and 'planning/after-theory360/scope-v1.json'in roadmap and 'searchable typed atlas'in synth)
out={'schema':'Theory360IndependentLateClosureIntegrity-v2','created_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'failures':fail,'verified_original_questions':63,'verified_new_facet_parent_incidences':137,'physical_raw_runtime_receipts':len(raw_refs),'all_full_parents_remain_pending':True,'native_constructor_replays':0,'final_root_validation_expected_to_reference_this_packet':True,'automatic_promotions':0,'initial_format_interpretation_corrected':'Question SHA uses canonical JSON of the string; raw profile records the full native_binding object. Initial false diagnostics are preserved separately; no input or evidence mutation.'};(O/'late-closure-integrity-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps({'checks':len(checks),'failures':fail,'raw_receipts':len(raw_refs),'all_full_parents_pending':True},indent=2))
