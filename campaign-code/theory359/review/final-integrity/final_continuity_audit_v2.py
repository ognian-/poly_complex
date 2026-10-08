"""Independent final physical/facet/successor audit; no mathematical execution."""
import pathlib,json,hashlib,gzip,subprocess,collections,re
ROOT=pathlib.Path(__file__).resolve().parents[4];OUT=ROOT/'campaign-code/theory359/review/final-integrity'
def load(p):return json.loads((ROOT/p).read_text())
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
fail=[];checks=0;verified={}
def check(ok,name,detail=None):
 global checks
 checks+=1
 if not ok:fail.append({'check':name,'detail':detail})
def pin(p,name='physical pin'):
 if p.get('commit'):
  raw=subprocess.check_output(['git','show',p['commit']+':'+p['path']],cwd=ROOT);actual=hashlib.sha256(raw).hexdigest()
 elif p['path']in verified:actual=verified[p['path']]
 else:
  try:actual=sha(p['path'])
  except OSError as e:check(False,name,{'path':p['path'],'error':str(e)});return
  verified[p['path']]=actual
 check(actual==p['sha256'],name,p['path'])
frozen=load('campaign-code/theory359/review/final-integrity/final-continuity-frozen-question.json')
for p in frozen['pins']:pin(p,'final prospectively frozen pin')
opening=load('campaign-code/theory359/execution-scope-v2.json');closed=load('campaign-code/theory359/execution-scope-v3.json');successor=load('planning/after-theory359/scope-v1.json');ad=load('theory359-commitment-adjudication-v2.json');rows={r['commitment_id']:r for r in ad['rows']};nextrows={r['commitment_id']:r for r in successor['questions']}
oldscope=next(p for p in load('campaign-code/theory359/review/final-integrity/frozen-question.json')['pins']if p['path']=='campaign-code/theory359/execution-scope-v2.json');check(sha(oldscope['path'])==oldscope['sha256']=='08a3c790121db3f6ae6a64d74d092ce7aedbba1162453410c8a627a8e0a460a3','reviewed prospectivev2 descriptor immutable')
check(closed['questions']==opening['questions'],'executedv3 original question block unchanged');check(closed['execution_status']=='executed'and successor['execution_status']=='prospective','execution versus successor states explicit');pin(closed['prospective_descriptor'],'executedv3 prospective descriptor')
raw=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes();events=[json.loads(s)for s in raw.splitlines()];prefix=opening['opening_prefix'];check(hashlib.sha256(raw[:prefix['bytes']]).hexdigest()==prefix['sha256']=='052663175104c40a35c25b8bc02c09e8b3b72525b8d37f4276ae61bf5b3107dc','228event immutable byteprefix');check(len(raw[:prefix['bytes']].splitlines())==228,'opening228events');check(len(events)==292,'final292events');check(all(e['sequence']==i+1 for i,e in enumerate(events)),'all event sequence positions');check(all(type(e['automatic_promotions'])is int and e['automatic_promotions']==0 for e in events),'all ledger strictzero promotion flags')
new=events[228:];changes=[e for e in new if e['event']=='change'];attempts=[e for e in new if e['event']=='attempt'];check(len(changes)==1 and len(attempts)==63 and len(new)==64,'one change+63 new attempts');check(changes[0]['sequence']==229,'root change precedes all final attempts');check({e['commitment_id']for e in attempts}==set(rows),'every full original root question attempted exactlyonce');check(changes[0]['changes']['commitment_ids']==opening['carried_commitment_ids'],'all63 explicit change reopening declarations');check(set(changes[0]['changes']['lines'])=={line for q in opening['questions']for line in q['lines']},'all original construction lineages changed/revisited')
# Independent minimal projection, sufficient to verify explicit closures and watcher chronology.
state={}
for e in events:
 if e['event']=='register':state[e['commitment_id']]={'status':e['status'],'register':e,'last_attempt':None,'last_change':e['sequence']}
 elif e['event']=='change':
  c=e['changes']
  for cid,item in state.items():
   if item['status']=='closed':continue
   reg=item['register'];affected=(set(reg['watch_lines'])&set(c['lines']))or('all-lines'in reg['watch_lines']and(c['lines']or c['inputs']))or(set(reg['watch_inputs'])&set(c['inputs']))or(set(reg['dependencies'])&set(c['commitment_ids']))or(cid in c['commitment_ids'])
   if affected:item['last_change']=e['sequence']
 elif e['event']=='attempt':
  item=state[e['commitment_id']];item['status']='closed'if e['outcome']=='closed'else'partial';item['last_attempt']=e
 elif e['event']=='reopen':state[e['commitment_id']]['status']='pending';state[e['commitment_id']]['last_change']=e['sequence']
pending={cid for cid,s in state.items()if s['status']!='closed'};check(len(state)==78 and len(pending)==63 and sum(s['status']=='closed'for s in state.values())==15,'78registered15closed63partial preserved');check(set(successor['carried_commitment_ids'])==set(successor['must_attempt_commitment_ids'])==set(nextrows)==pending,'complete successor has exactly63 unfinished commitments');check({cid for b in successor['execution_batches']for cid in b['commitment_ids']}==pending,'executionbatches sequenceall63');check(successor['opening_event_count']==292 and successor['opening_prefix']['bytes']==len(raw)and successor['opening_prefix']['sha256']==hashlib.sha256(raw).hexdigest(),'successor starts from exact latest292eventprefix');check(successor['primary_deliverable']=='searchable typed atlas','atlas remains primary deliverable')
for qid,r in rows.items():
 a=next(e for e in attempts if e['commitment_id']==qid);n=nextrows[qid];original=next(q for q in opening['questions']if q['commitment_id']==qid)
 check(a['sequence']>state[qid]['last_change'],'all watched changes get later actual pass',qid)
 check(a['question_addressed']==n['question']==original['question']==r['question'],'exact full original question preserved',qid)
 check(a['completion_test_addressed']==n['completion_test']==original['completion_test']==r['completion_test'],'exact full original completiontest preserved',qid)
 check(a['outcome']==n['status']=='partial'and a['adjudicated_by']=='root'and not r['full_parent_closed'],'all broad parents remain rootpartial',qid)
 for name,rootname in [('retained_facets','retained_facets'),('new_facets_from_theory359','new_facets_from_theory359'),('accepted_source_facets','accepted_cross_facets'),('accepted_actual_math_facets','accepted_actual_math_facets'),('source_ids','source_ids'),('source_context_refs','source_context_refs'),('retained_guards','retained_guards'),('dependencies','dependencies'),('watch_lines','watch_lines'),('watch_inputs','watch_inputs'),('integrated_local_advances','actual_new_advances'),('local_evidence','proofs'),('original_registered_next_action','original_registered_next_action'),('next_action','next_action'),('remaining_full_question','remaining_full_question')]:
  check(n[name]==r[rootname],'successor exact root field '+name,qid)
 for name in ['new_facets_from_theory357','new_facets_from_theory358']:
  check(n.get(name,[])==original.get(name,[]),'historical facets stay explicit '+name,qid)
 for name in ['dependencies','watch_lines','watch_inputs','retained_guards']:
  check(set(original[name]).issubset(n[name]),'all old dependencies/watches/guards conserved '+name,qid)
 check(a['changes']=={'lines':[],'inputs':[],'commitment_ids':[]},'postchange attempt adds no unreviewed later changes',qid)
 check(a['atlas_disposition']['status']=='published'and a['atlas_disposition']['actual_full_question_constructor']is False,'typedpartial atlas disposition honest',qid)
 check(n['last_attempt_evidence']==a['evidence']and n['last_root_result']==a['result'],'successor pins actual latest root attempt',qid)
 for p in a['evidence']+n['local_evidence']:pin(p,'root attempt/local proof pin')
source=load('campaign-code/theory359/corpus/selected-source-pins.json')['sources'];check(len(source)==39,'39selectedsources conserved');check(sum(len(s['parent_associations'])for s in source)==177,'177source parent associations conserved')
for s in source:
 for qid in s['parent_associations']:check(s['source_id']in nextrows[qid]['source_ids'],'selected source visible in every successor parent',{'source':s['source_id'],'parent':qid})
facets=load('campaign-code/theory359/corpus/advisory-by-question.json')['new_or_reopened_cross_lineage_facets'];check(len(facets)==9 and sum(len(f['parents'])for f in facets)==70,'nine source facets70 associations')
for f in facets:
 for qid in f['parents']:check(f in nextrows[qid]['accepted_source_facets'],'source facet survives every promised parent',{'facet':f['facet_id'],'parent':qid})
math={f['facet_id']:f for q in ad['rows']for f in q['accepted_actual_math_facets']};check(len(math)==10,'tenactual mathematics facets')
for fid,f in math.items():
 for qid in f['parents']:check(f in nextrows[qid]['accepted_actual_math_facets'],'actual math facet survives every mapped parent',{'facet':fid,'parent':qid})
check(set(closed['closure_evidence'])=={'prospective_search','source_mechanisms','atlas_publication','successor_scope'},'four actual closure evidence lanes')
for lane,pins in closed['closure_evidence'].items():
 check(bool(pins),'closure lane populated',lane)
 for p in pins:pin(p,'closure lane physicalpin '+lane)
check(len(closed['closure_evidence']['successor_scope'])==1 and closed['closure_evidence']['successor_scope'][0]['path']=='planning/after-theory359/scope-v1.json','exactlyone complete latest successor handoff')
for f in ['discovery-frontier/manifest-v7.json','theory359-frontier-closure-inputs.json']:
 a=load(f)
 for key in ['parent_manifest','event_prefix','root_adjudication','publication','scope','successor','execution_scope']:
  if isinstance(a.get(key),dict)and 'sha256'in a[key]:pin(a[key],'final frontier record pin')
 if f.endswith('closure-inputs.json'):
  for p in a['runtime_receipts']:pin(p,'actual runtime receipt pin')
ptr=load('research-frontier-current.json');check(ptr['closure'].endswith('campaign-code/theory359/execution-scope-v3.json'),'maintained closure uses executedv3')
for name in ['frontier_manifest','scope','commitment_scope']:pin(ptr[name],'maintained frontier pointer')
for current,snapshot in [('search-current.json','theory359-search-current-v3.json'),('search-manual.md','theory359-search-manual-v3.md')]:check((ROOT/current).read_bytes()==(ROOT/snapshot).read_bytes(),'maintained final documentation matches immutablev3snapshot',current)
config2=load('theory359-search-current-v2.json');config3=load('theory359-search-current-v3.json');check(all(config2[k]==config3[k]for k in ['backend','data','entrypoint']),'v3documentation leaves actualbackend/data/entrypoint unchanged')
for p in [successor['current_manual'],successor['current_search_configuration']]:pin(p,'successor operating snapshot')
manifest=load('campaign-code/theory359/review/runtime/runtime-review-manifest-v2.json');pin(manifest['advice'],'runtime main advice');check(manifest['final_frozen_input_verification']is True,'runtime final inputverification recorded')
for p in manifest['evidence']+manifest['raw_receipts']:pin(p,'fresh runtime evidence physical pin')
raw_uncompressed=0
for p in manifest['raw_receipts']:
 if 'uncompressed_sha256'in p:
  b=gzip.decompress((ROOT/p['path']).read_bytes());raw_uncompressed+=len(b)
  check(hashlib.sha256(b).hexdigest()==p['uncompressed_sha256']and len(b)==p['uncompressed_bytes'],'runtime raw receipt decompress integrity',p['path'])
ready=load('campaign-code/theory359/review/runtime/ready-freeze-v2.json');print('runtime ready keys',list(ready))
ready_pins=ready.get('pins',ready.get('inputs',[]));check(len(ready_pins)==3727,'3727final runtime input pins')
historical_policy_snapshots={'search-current.json':'theory359-search-current-v2.json','search-manual.md':'theory359-search-manual-v2.md'}
historical_transitions=[]
for p in ready_pins:
 if p['path']in historical_policy_snapshots:
  snapshot=historical_policy_snapshots[p['path']]
  pin(dict(p,path=snapshot),'runtime historical pointer matches immutable v2snapshot')
  historical_transitions.append({'runtime_observed_path':p['path'],'runtime_frozen_sha256':p['sha256'],'immutable_historical_snapshot':snapshot,'current_documentation_sha256':sha(p['path']),'authorized_transition':'post-runtime documentation revision3; mathematical backend/data/native goals/recipes unchanged'})
 else:pin(p,'runtime frozen inputphysicalpin')
check(len(historical_transitions)==2,'two documented historical mutable-pointer transitions')
baseconfig=dict(config3);baseconfig.pop('documentation_revision')
check(baseconfig==config2,'current config changes only documentation_revision metadata')
doc=load('theory359-documentation-clarification.json')
for name in ['correction_record','current_configuration','current_manual','previous_manual','runtime_manifest']:pin(doc[name],'authorized documentation transition proof')
check(doc['native_dependencies_changed']is False and doc['operational_recipes_changed']is False,'documentation delta makes no mathematical/runtime change')
manual2=(ROOT/'theory359-search-manual-v2.md').read_text();manual3=(ROOT/'theory359-search-manual-v3.md').read_text();blocks=lambda t:re.findall(r'(?ms)^```[^\n]*\n(.*?)^```',t)
check(blocks(manual2)==blocks(manual3),'every fenced operational/historical recipe bytebody unchanged')
check('closure --scope campaign-code/theory359/execution-scope-v3.json'in manual3,'final manual uses executedv3 closure descriptor')
finalinfo=load('campaign-code/theory359/final-current-info-receipt.json')
check(finalinfo['exit_code']==0 and finalinfo['result']['backend']==config3['backend']and finalinfo['result']['data']==config3['data'],'actual currentv3 info receipt matches unchanged backend/data')
check(finalinfo['result']['configuration']['sha256']==sha('theory359-search-current-v3.json'),'actualv3 info configuration provenance exact')
profiles=load('campaign-code/theory359/review/runtime/profiles-receipt.json');check(len(profiles['profiles'])==13 and all(p['status']=='constructed'and p['checker_calls']==1 for p in profiles['profiles']),'all13 literalprofiles actual constructed receipts')
questions=load('campaign-code/theory359/review/runtime/original-questions-receipt.json');check(len(questions['source_and_adjudication_queries'])==63,'all63 actual runtime questionreceipts')
for q in questions['source_and_adjudication_queries']:
 check(q['original_question']==rows[q['case_id']]['question']and q['root_context_rows']==1 and q['source_native_checker_calls']==0,'fresh originalquestion/sourcecontext without nativecall',q['case_id'])
policy=load('campaign-code/theory359/review/runtime/current59-policy-receipt.json');check(policy['equal_limit_episodes']==189 and policy['native_constructor_calls']==0 and policy['semantic_or_first_origin_gain_claimed']is False,'equalbudget189symbolic episodes honest authority')
halo=load('campaign-code/theory359/review/runtime/conditioned-halo.json');check(len(halo['clients'])==4 and halo['hard_gates']==15 and halo['checker_calls']==0 and halo['inventory_absence_is_impossibility']is False,'four standing client unchanged boundedhalo')
manual=load('campaign-code/theory359/review/runtime/manual-recipes-receipt.json');check(len(manual['commands'])==9 and all(p['exit_code']==0 for p in manual['commands']),'nineactualmanualrecipes pass')
# Initial full3678pin epoch and 35pin metadata extension keep their exact activation digests.
check(sha('theory359-runtime-dependencies.json')=='6571373d8f74458ece41730a1fa338ec903d25ea99a0650a9bc1111bc01da8f6','native activation manifest unchanged');check(sha('theory359-search-revision-dependencies.json')=='5f3d41cd52deec43684928f05e7161fbb27e006f7169e0e16b122b62d99a9f83','metadata extension manifest unchanged')
for p in frozen['pins']:check(sha(p['path'])==p['sha256'],'final audited frontier artifacts unchanged at end',p['path'])
status=subprocess.check_output(['git','status','--short'],cwd=ROOT,text=True)
changed=subprocess.check_output(['git','diff','--name-only'],cwd=ROOT,text=True).splitlines()
paths=subprocess.check_output(['git','ls-files','-co','--exclude-standard','-z'],cwd=ROOT).split(b'\0');overs=[];newmax=(0,None)
for b in paths:
 if not b:continue
 p=ROOT/b.decode()
 if p.is_file():
  n=p.stat().st_size
  if n>=100*1024*1024:overs.append({'path':str(p.relative_to(ROOT)),'bytes':n})
  if ('theory359'in str(p.relative_to(ROOT))or '416'in p.name)and n>newmax[0]:newmax=(n,str(p.relative_to(ROOT)))
check(not overs,'all commitcandidate files below100MiB',overs)
receipt={'schema':'Theory359FinalIndependentContinuityIntegrityReceipt-v2','previous_audit':{'path':'campaign-code/theory359/review/final-integrity/final-continuity-receipt.json','sha256':sha('campaign-code/theory359/review/final-integrity/final-continuity-receipt.json')},'historical_policy_transitions':historical_transitions,'runtime_current_physical_pins':len(ready_pins)-len(historical_transitions),'runtime_historical_snapshot_equivalent_pointer_pins':len(historical_transitions),'configuration_changes_only_documentation_metadata':True,'fenced_operational_recipes_unchanged':True,'automatic_promotions':0,'status':'PASS'if not fail else'FAIL','checked_assertions':checks,'physical_pin_paths_checked':len(verified),'mathematical_constructor_calls':0,'historical_replay_calls':0,'opening_prefix':{'events':228,'bytes':prefix['bytes'],'sha256':prefix['sha256']},'final_ledger_events':len(events),'new_root_postchange_full_question_attempts':63,'full_question_parent_closures':0,'historical_closed_questions_unchanged':15,'successor_full_pending_questions':63,'source_identities':39,'source_parent_associations':177,'source_facets':9,'source_facet_parent_associations':70,'actual_math_facets':10,'original_registered_actions_conserved':63,'prospectivev2_preserved_executedv3':True,'runtime_frozen_inputs':len(ready_pins),'raw_receipts_verified':len(manifest['raw_receipts']),'raw_receipts_total_uncompressed_bytes':raw_uncompressed,'actual_profiles_constructed':13,'actual_original_runtime_questions':63,'equal_budget_symbolic_episodes':189,'actual_manual_recipes':9,'scope_metadata_warning_resolved':True,'files_at_or_over100MiB':overs,'largest_campaign_file':{'bytes':newmax[0],'path':newmax[1]},'tracked_mutation_intent_observed':changed,'worktree_clean':not bool(status.strip()),'worktree_cleanup_pending_root_commits':bool(status.strip()),'failures':fail,'limits':'Artifact/continuity audit; mathematical authority remains root-scoped proofs and separate reviews. Historical no-path and halo results remain bounded. No native mathematical execution performed by this auditor.'}
(OUT/'final-continuity-receipt-v2.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n');print(json.dumps({'status':receipt['status'],'checks':checks,'physical_paths':len(verified),'failures':fail,'tracked_mutations':changed,'largest_campaign_file':receipt['largest_campaign_file']},indent=2))
