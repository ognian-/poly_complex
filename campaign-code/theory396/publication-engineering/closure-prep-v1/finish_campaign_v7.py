"""Root-only Theory396 closure gates; preparation and import perform no mutation.

The helper validates evidence and writes documentary closure receipts only when
explicitly invoked by root. It never pushes, commits, opens Theory397 or calls
the goal tool. Prospective binding investigations are not independent proofs.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from datetime import datetime,timezone
import argparse,json,os,re,subprocess,sys,tempfile
R=Path(__file__).resolve().parents[4]
C=396;NEXT=397;APPLY=False;PLANNED={};D='campaign-code/theory396/root/'
BASELINE='theory396-baseline.json';VALIDATION='theory396-validation-v1.json'
SUCCESSOR='planning/after-theory396/scope-v1.json'
PUBLIC=D+'public-validation/review-v1.json'
LOCAL_REVIEW='campaign-code/theory396/review-publication/local-binding-review-v1.json'
CAP=100_000_000
sys.path.insert(0,str(R/'campaign-code/theory396/publication-prep'))
from campaign_context_v1 import load_capture,validate_baseline,read_pinned
from input_versions_v1 import validate_input_versions,input_path
from compact_questions_v1 import resolve_questions,preserve_successor_history
from current_receipt_views_v2 import current_runtime_counts,current_trajectory_check

def need(ok,why):
 if not ok:raise ValueError(why)
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=PLANNED[p] if p in PLANNED else (R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x,mutable=False):
 raw=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();need(len(raw)<CAP,'Closure artifact100MB bound')
 target=(R/p).resolve();need(target.is_relative_to(R)and not(R/p).is_symlink(),'Contained nonsymlink output required')
 if target.exists()and not mutable:
  need(target.read_bytes()==raw,'Immutable output differs: '+p);return pin(p)
 if not APPLY:
  PLANNED[p]=raw;return pin(p)
 target.parent.mkdir(parents=True,exist_ok=True)
 fd,tmp=tempfile.mkstemp(prefix='.'+target.name+'.',dir=target.parent)
 try:
  with os.fdopen(fd,'wb')as f:f.write(raw);f.flush();os.fsync(f.fileno())
  if mutable:os.replace(tmp,target)
  else:
   try:os.link(tmp,target)
   except FileExistsError:need(target.read_bytes()==raw,'Concurrent immutable output differs: '+p)
 finally:
  if os.path.exists(tmp):os.unlink(tmp)
 return pin(p)
def git(*args):return subprocess.check_output(['git',*args],cwd=R,text=True).strip()
def unique_pairs(rows,label,records=False):
 need(type(rows)is list,label+' must be a list');pairs=[]
 for row in rows:
  p=(row['commitment_id'],row['facet_id'])if records else row
  need(type(p)in(list,tuple)and len(p)==2 and all(type(s)is str and s for s in p),label+' invalid pair');pairs.append(tuple(p))
 need(len(set(pairs))==len(pairs),label+' duplicate');return set(pairs)
def effort_path():return read(input_path('record_assembly'))['source_context']['paper_execution_effort_receipt']
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def exact_partition(old_lifecycle,lifecycle,opening,successor,local,review,residual):
 """Conserve exact whole bindings, including evidence-bearing completed prefix."""
 for label,x in [('old lifecycle',old_lifecycle),('lifecycle',lifecycle),('opening',opening),('successor',successor),('local',local),('review',review),('residual',residual)]:zero(x,label)
 old=old_lifecycle['completed_bindings'];now=lifecycle['completed_bindings']
 need(now[:len(old)]==old,'Completed evidence prefix changed')
 previous=unique_pairs(old,'old completed',True);completed=unique_pairs(now,'completed',True)
 need(previous==completed,'Theory396 has no reviewed new whole-binding closure')
 need(lifecycle['adjudicated_by']=='root'and lifecycle['all_broad_original_parents_pending']is True,'Lifecycle authority/parents')
 need(lifecycle['preserve_all_historical_contexts']is True and lifecycle['operative_exclusions_are_exact_completed_bindings']is True,'Lifecycle conservation')
 need(local['root_adjudicated']is True and local['adjudicated_by']=='root','Root local decision required')
 need(local['completed_bindings']==[]and local['record_ids']==[]and local['new_whole_binding_closures']==0,'Unreviewed binding closure')
 need(local['full_parent_closed']is False and local['remaining_broader_questions_retained']is True,'Broad question dropped')
 need(review['recommendation']=='PRESERVE-EXACT-COMPLETED-PREFIX'and review['bindings']==[]and review['record_ids']==[]and review['new_producers']==[],'Independent closure review differs')
 need(review['completed_prefix_exactly_preserved']is True and review['new_whole_binding_closures']==review['broad_parent_closures']==0,'Independent closure authority')
 need(review['do_not_rewrite_historical_record_or_contexts']is True and review['preserve_completed_binding_as_input_and_reopen_after_dependency_change']is True,'Independent history boundary')
 historical=unique_pairs(opening['all_historical_pairs'],'historical');operative=unique_pairs(opening['operative_pairs'],'operative')
 need(successor['all_historical_pairs']==opening['all_historical_pairs'],'Historical pair order/content changed')
 need(unique_pairs(opening['completed_local_pairs'],'opening completed')==previous,'Opening completed partition differs')
 need(unique_pairs(successor['completed_local_pairs'],'successor completed')==completed,'Successor completed partition differs')
 need(unique_pairs(successor['operative_pairs'],'successor operative')==operative==historical-completed,'Exact operative partition differs')
 for v in [opening,successor]:need(v['historical_contexts_preserved']is True and v['scoped_results_are_inputs']is True,'View authority boundary')
 need(not successor['pending_record_ids'],'Companion pending facets need a reviewed new policy')
 targets=residual['residual_targets'];need(residual['root_adjudicated']is True and targets,'Root residual decisions required')
 touched=set()
 for rid,t in targets.items():
  need(not t.get('full_parent_closed')and not t.get('new_pending_records'),'Residual closes parent/adds companion')
  for k in ['existing_bindings','cross_line_guard_bindings']:touched|=unique_pairs(t.get(k,[]),rid+k,True)
 need(touched<=operative and not touched&completed,'Residual points outside pending partition')
 need(local['old_completed_inputs']==local['new_completed_inputs']==review['old_completed_inputs']==review['total_completed_inputs']==len(completed),'Completed count differs')
 need(local['prospective_binding_investigations']==len(operative),'Prospective binding count differs')
 return dict(parents=len({p for p,_ in historical}),facets=len({f for _,f in operative}),bindings=len(operative),completed_inputs=len(completed),new_whole_binding_closures=0)
def final_state_assertions(s):
 """Pure actual-clean/documentary-push predicate, exercised by hostile fixtures."""
 need(s['campaign']==C and s['successor_campaign']==NEXT,'Wrong campaign')
 for k in ['clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor']:
  need(s[k]is True,'Missing final condition: '+k)
 need(type(s['head'])is str and re.fullmatch('[0-9a-f]{40}',s['head'])is not None,'Malformed HEAD')
 need(s['head']==s['upstream_head']==s['remote_head'],'HEAD/upstream/actual remote differ')
 zero(s,'final state')
 return dict(campaign_scope_achieved=True,goal_scope_achieved=False,eligible_for_tool_goal_completion=False,goal_complete=False,enclosing_goal_still_active=True,automatic_promotions=0)
def source_growth_contract(old_sources,new_sources,admission,old_ref,new_ref,record_ids,tests):
 need(new_sources['source_actions']==old_sources['source_actions'],'Literal original source actions changed')
 old=old_sources['additional_source_followups'];new=new_sources['additional_source_followups']
 need(type(new)is list and new[:len(old)]==old,'Supplemental original source prefix changed')
 need(all(type(x)is dict and type(x.get('id'))is str and x['id'] for x in new),'Invalid supplemental identity')
 need(len({x['id']for x in new})==len(new),'Duplicate supplemental identity')
 added=new[len(old):]
 if not added:return []
 need(type(admission)is dict and admission.get('root_adjudicated')is True and admission.get('adjudicated_by')=='root','New source growth requires root admission')
 zero(admission,'source growth')
 need(admission.get('old_sources')==old_ref and admission.get('new_sources')==new_ref,'Source growth pins differ')
 rows=admission.get('accepted',[])
 need(type(rows)is list and len(rows)==len(added) and {r['id']for r in rows}=={r['id']for r in added},'New source admission identity mismatch')
 bytest={t['id']:t for t in tests}
 for row in rows:
  need(row.get('record_id')in record_ids and row.get('successor_test_id')in bytest,'New source lacks current result or successor')
  need(row['record_id']in bytest[row['successor_test_id']]['consumes_record_ids'],'New source successor does not consume result')
  need(type(row.get('evidence'))is list and row['evidence'] and all({'path','bytes','sha256'}<=r.keys()for r in row['evidence']),'New source lacks pinned evidence')
 return rows

def validate_source_growth(old_sources,new_sources,old_ref,new_ref,record_ids,tests):
 path='campaign-code/theory396/root/source-growth-admission-v1.json'
 grew=len(new_sources['additional_source_followups'])>len(old_sources['additional_source_followups'])
 admission=read(path)if grew else None
 rows=source_growth_contract(old_sources,new_sources,admission,old_ref,new_ref,record_ids,tests)
 if rows:checked_pin_tree(admission)
 return rows

def artifact_sizes(base,clean=False):
 """Current changed/untracked artifacts plus every newly committed blob."""
 if clean:
  head=git('rev-parse','HEAD');need(not git('status','--porcelain'),'Clean inventory requires a clean tree')
  changed=subprocess.check_output(['git','diff-tree','--no-commit-id','--no-renames','--name-only','-r','-z',base,head],cwd=R)
  need(git('rev-parse','HEAD')==head and not git('status','--porcelain'),'Clean inventory state changed')
 else:
  changed=subprocess.check_output(['git','diff','--no-renames','--name-only','-z',base],cwd=R)
 changed+=subprocess.check_output(['git','ls-files','-o','--exclude-standard','-z'],cwd=R)
 files=[]
 for b in set(changed.split(b'\0')):
  if not b:continue
  name=b.decode();p=R/name
  if p.is_file():files.append(dict(path=name,bytes=p.stat().st_size))
 obj=subprocess.check_output(['git','rev-list','--objects',base+'..HEAD'],cwd=R).splitlines();names={line.split(b' ',1)[0].decode():line.split(b' ',1)[1].decode(errors='replace')if b' 'in line else ''for line in obj}
 blobs=[]
 if names:
  proc=subprocess.run(['git','cat-file','--batch-check=%(objectname) %(objecttype) %(objectsize)'],cwd=R,input='\n'.join(names)+'\n',text=True,capture_output=True,check=True)
  for line in proc.stdout.splitlines():
   oid,kind,size=line.split()
   if kind=='blob':blobs.append(dict(oid=oid,path=names[oid],bytes=int(size)))
 need(all(x['bytes']<CAP for x in files+blobs),'Artifact or committed blob exceeds decimal100MB')
 if clean:need(git('rev-parse','HEAD')==head and not git('status','--porcelain'),'Clean inventory state changed after blob enumeration')
 return dict(status='PASS',decimal_byte_cap=CAP,current_changed_and_untracked_files=len(files),committed_new_blobs=len(blobs),largest_current=sorted(files,key=lambda r:r['bytes'],reverse=True)[:12],largest_committed=sorted(blobs,key=lambda r:r['bytes'],reverse=True)[:12],scope='All current changes and untracked files plus every newly reachable committed blob since baseline, including subsequently deleted blobs.')
def public_review_counts(public,new_ids,publication):
 zero(public,'public review');need(public['status']=='PASS','Actual public validation did not pass')
 need(public['aliases_equal_published_snapshots']is True and public['published_manual_and_config_unchanged']is True,'Published manual/config changed')
 need(type(public['literal_fenced_commands'])is int and public['literal_fenced_commands']>0,'No literal manual command checked')
 calls=public['checked_invocations'];need(calls and all(r['passed']is True for r in calls),'Public invocation failure')
 for r in calls:
  need(type(r['returncode'])is int and type(r.get('command'))in(str,list),'Public invocation command/exit required')
  need(all(type(r.get(k))is dict and {'path','bytes','sha256'}<=r[k].keys()for k in ['input','output']),'Public invocation input/output pins required')
 successes={r['service_id']for r in calls if r['returncode']==0}
 need(new_ids<=successes,'Some new service has no successful actual public invocation')
 manual=public['manual_commands'];need(len(manual)>=public['literal_fenced_commands']and all(r['passed']is True and r['returncode']==r['expected_returncode']for r in manual),'Literal manual command failure')
 expected=dict(total=publication['cumulative_reviewed_records'],scoped_results=publication['cumulative_scoped'],pending_questions=publication['cumulative_pending'])
 need(public['reviewed_library']==expected,'Actual public written-library counts differ')
 return dict(public_runtime_invocations=len(calls),literal_manual_commands=public['literal_fenced_commands'])
def checked_pin_tree(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():
   expected={k:x[k]for k in ['path','bytes','sha256']}
   if x['path']=='discovery-frontier/commitments-v1.jsonl':
    raw=(R/x['path']).read_bytes()[:x['bytes']]
    actual=dict(path=x['path'],bytes=len(raw),sha256=sha256(raw).hexdigest())
   else:actual=pin(x['path'])
   need(actual==expected,'Changed final pinned input: '+x['path'])
  for v in x.values():checked_pin_tree(v)
 elif type(x)is list:
  for v in x:checked_pin_tree(v)
def verified_validation():
 x=read(VALIDATION);need(x['status']=='PASS-WITH-EXPLICIT-GUARDS'and x['goal_complete']is False,'Invalid campaign validation');checked_pin_tree(x);return x

def current_documentary_inputs(contract,root=R):
 """Resolve final note/specification by exact admitted contract pins, never v1 guesses."""
 root=Path(root).resolve()
 need(contract.get('root_adjudicated')is True,'Current contract lacks root adjudication')
 zero(contract,'current contract')
 stems={'mathematical_adjudication':('mathematical-adjudication','md'),
        'coordinate_specification':('coordinate-specs','json')}
 resolved={}
 for role,(stem,suffix)in stems.items():
  item=contract[role]
  need(type(item)is dict and set(item)=={'path','bytes','sha256'},'Exact current contract pin required: '+role)
  need(type(item['path'])is str and re.fullmatch(re.escape(D+stem)+r'-v[1-9][0-9]*\.'+suffix,item['path'])is not None,'Wrong current contract role/version: '+role)
  need(type(item['bytes'])is int and 0<item['bytes']<CAP and type(item['sha256'])is str and re.fullmatch('[0-9a-f]{64}',item['sha256'])is not None,'Invalid current contract digest: '+role)
  path=root/item['path'];need(not path.is_symlink()and path.resolve()==path,'Current contract input must be literal/confined: '+role)
  raw=path.read_bytes();need(len(raw)==item['bytes']and sha256(raw).hexdigest()==item['sha256'],'Current contract input changed: '+role)
  resolved[role]=item['path']
 return resolved

def coordinate_specification_check(specification,coordinate_delta):
 specs=specification['coordinates'];rows=coordinate_delta['records']
 need(len(specs)==len(rows)==coordinate_delta['new_count'],'Actual coordinate specification count differs')
 need(all(type(s)is list and len(s)==3 for s in specs),'Malformed coordinate specification')
 need([(r['name'],r['carrier'],r['values'])for r in rows]==[tuple(s)for s in specs],'Published coordinate names/carriers/values differ from current root specification')
 return True

def count_routing(contract,publication,capture,config,runtime,native,record_count,service_count,work_numbers,coordinate_count):
 """Pure dynamic contract/count routing; Source and entrypoint union are distinct."""
 for key in ('record_count','work_count','coordinate_count','new_checked_services','new_native_rules','new_native_interfaces'):
  need(type(contract[key])is int and contract[key]>=0,'Invalid contract count: '+key)
 need(record_count==contract['record_count']==publication['scoped_mathematical_records'],'Record count differs')
 need(publication['pending_new_questions']==0,'New pending rows require a separate closure policy')
 need(service_count==capture['previous_checked_service_count']+contract['new_checked_services']==publication['total_checked_services']==runtime['total_services'],'Service count differs')
 need(publication['new_checked_services']==runtime['new_services']==contract['new_checked_services'],'New service count differs')
 need(len(work_numbers)==len(set(work_numbers))==contract['work_count'],'Work count or uniqueness differs')
 first=contract.get('first_work_number',capture['first_work_number'])
 need(first==capture['first_work_number']and sorted(work_numbers)==list(range(first,first+len(work_numbers))),'Work range differs')
 need(coordinate_count==contract['coordinate_count'],'Coordinate count differs')
 need(native is None,'This adapter has no new native admission')
 for key in ('new_native_rules','new_native_interfaces'):
  need(contract[key]==publication[key]==runtime[key]==0,'Unsupported native addition: '+key)
 source=(capture['native_rules'],capture['native_interfaces'])
 need((config['runtime_revision']['native_rules'],config['runtime_revision']['native_interfaces'])==source,'Source revision changed')
 need((runtime['inherited_Source_rules'],runtime['inherited_Source_interfaces'])==source,'Runtime Source counts differ')
 ext=config.get('native_composition_extension',{})
 union=(capture['current_entrypoint_rule_union'],capture['current_entrypoint_interface_union'])
 need(ext==capture['native_composition_extension'],'Inherited native extension changed')
 need((runtime['current_entrypoint_rule_union'],runtime['current_entrypoint_interface_union'])==union,'Current entrypoint union differs')
 need(config['entrypoint']==capture['current_entrypoint'],'Inherited current router changed')
 return dict(scoped_records=record_count,checked_services_total=service_count,inherited_checked_services=capture['previous_checked_service_count'],new_checked_services=contract['new_checked_services'],native_rules=source[0],native_interfaces=source[1],current_entrypoint_rule_union=union[0],current_entrypoint_interface_union=union[1],new_native_rules=contract['new_native_rules'],new_native_interfaces=contract['new_native_interfaces'],work_count=len(work_numbers),coordinate_count=coordinate_count)

def trajectory_check(t):
 need(t['status']=='PASS'and not t['training_performed']and not t['learned_model_used']and t['training_effective_sample_size']==0,'Trajectory training authority changed')
 need(t['readiness_gate']is False and t['reinforcement_learning']is False and t['return_conditioning']is False,'Trajectory readiness gate changed')
 ps=t['policy_results'];need(len(ps)>=2,'Two baseline policies required')
 budgets=[[(o['case'],o['checker_budget'],o['checker_calls'])for o in row['outcomes']]for row in ps.values()]
 need(all(x==budgets[0]for x in budgets),'Per-case allocated/actual checker budgets differ')
 for row in ps.values():
  need(row['actual_checker_calls']==sum(o['checker_calls']for o in row['outcomes'])and row['allocated_checker_budget']==sum(o['checker_budget']for o in row['outcomes']),'Trajectory budget arithmetic differs')
  need(all(0<=o['checker_calls']<=o['checker_budget']for o in row['outcomes']),'Checker budget exceeded')
 need(t['leakage_audit']['companion_receipts_grouped']is True and t['leakage_audit']['first_origin_claim']is False,'Family/leakage authority changed')
 need('temporal_holdout'in t and 'whole_lineage_holdout'in t and 'bounded_no_path'in t,'Missing holdout/no-path qualifications')
 return dict(canonical_checker_receipts=t['canonical_cases'],symbolic_trajectory_traces=t['raw_trajectory_records'],training_ESS=0,readiness_gate=False)

def work_manifest_check(manifest,previous_manifest_pin,work_numbers):
 """Campaign work manifests append by exact parent pin, without duplicating old rows."""
 zero(manifest,'work manifest')
 need(manifest['parent']==previous_manifest_pin,'Work manifest predecessor pin differs')
 rows=manifest['works'];need(type(rows)is list and len(rows)==len(work_numbers),'New work count differs')
 paths=[r['path']for r in rows]
 need(len(paths)==len(set(paths))and set(paths)=={f'work-{n}.md'for n in work_numbers},'New work identities differ')
 return True

def validate():
 need(__debug__,'Use ordinary Python')
 roles=validate_input_versions(R);role=lambda k:roles['inputs'][k]['path']
 b=read(BASELINE);capture=load_capture();validate_baseline(b,capture);opening_scope=read_pinned(R,b['execution_scope']);opening_questions=resolve_questions(opening_scope)
 selected=read(role('selected_records'));contract=read(D+'publication-contract-v1.json');pub=read('theory396-scoped-math-publication-v1.json');current_inputs=current_documentary_inputs(contract)
 lifecycle=read(role('local_debt_lifecycle'));con=read(D+'continuity-conservation-v1.json');closure=read(D+'official-closure-check-v1.json');successcheck=read(D+'official-successor-check-v1.json');local=read(D+'local-binding-completion-v1.json');review=read(LOCAL_REVIEW)
 # Root decision and later independent review are separate mandatory inputs, pinned below.
 partition=exact_partition(read_pinned(R,opening_scope['local_debt_lifecycle']),lifecycle,read_pinned(R,opening_scope['operative_binding_view']),read_pinned(R,con['operative_view']),local,review,read(role('residual_decisions')))
 for k in ('parents','facets','bindings','completed_inputs'):need(partition[k]==b['counts'][k],'Baseline partition differs: '+k)
 for x,name in [(selected,'selected'),(contract,'contract'),(pub,'publication'),(con,'conservation'),(closure,'official closure'),(successcheck,'official successor')]:zero(x,name)
 need(selected['root_adjudicated']is True and contract['root_adjudicated']is True,'Root admission missing')
 need(closure['status']==successcheck['status']==con['status']=='PASS','Official closure/successor/conservation failed')
 successor=read(SUCCESSOR);preserve_successor_history(opening_scope,successor);pending=closure['pending'];need(len(pending)==len(set(pending))==partition['parents']and set(pending)=={q['commitment_id']for q in successor['questions']},'Pending parent set differs')
 need(successcheck['pending']==partition['parents']and successcheck['all_pending_in_scope']is True,'Successor pending coverage differs')
 need(closure['attempted']==con['partial_attempts']==partition['parents'],'Attempt parent count differs')
 need(con['opening_events']==b['ledger_events']and con['closing_events']==con['opening_events']+con['partial_attempts']+con['change_events'],'Ledger event accounting differs')
 need(con['inherited_contexts']==con['successor_contexts']==b['counts']['contexts'],'Context conservation differs')
 need(con['literal_actions_preserved']==b['counts']['source_actions']and con['ledger_prefix_preserved']is True and con['all_context_prefixes_preserved']is True,'Source/history conservation differs')
 need(con['successor_bindings']==partition['bindings']and con['successor_facets']==partition['facets']and con['completed_local_bindings']==partition['completed_inputs'],'Successor partition differs')
 need(successor['successor_campaign']==NEXT and successor['successor_opened']is False and successor['goal_complete']is False,'Successor opened or goal prematurely complete')
 ids=[r['id']for r in selected['records']];need(len(ids)==len(set(ids))==lifecycle['new_completed_scoped_clauses'],'Scoped record identities differ')
 registry=read('atlas-deltas/theory396/checked-source-services-v1.json');old=read_pinned(R,b['checked_services']);rows=registry['services'];oldrows=old['services']
 need(rows[:len(oldrows)]==oldrows and len(rows)==len({r['id']for r in rows}),'Inherited service prefix changed or duplicates')
 need(registry['receiver_qualifications']==old['receiver_qualifications']and registry['required_qualification_service_ids']==old['required_qualification_service_ids'],'Inherited service qualifications changed')
 public=read(PUBLIC);pc=public_review_counts(public,{r['id']for r in rows[len(oldrows):]},pub);need(public['checked_services_discovered']==len(rows),'Public service count differs');checked_pin_tree(public)
 cfg=read('theory396-search-current-v1.json');need((R/'search-current.json').read_bytes()==(R/'theory396-search-current-v1.json').read_bytes()and(R/'search-manual.md').read_bytes()==(R/'theory396-search-manual-v1.md').read_bytes(),'Live aliases differ from immutable snapshots')
 sys.path.insert(0,str(R/'apoly'));from checked_source_service_qualified import load as load_checked
 admitted,_,_,_=load_checked(str(R/'search-current.json'));need(admitted==rows,'Actual public qualified service loader differs')
 from native_admission_v1 import validate_native
 native=validate_native(contract);need(native is None,'This closure supports zero new native additions')
 runtime_raw=read('campaign-code/theory396/runtime-review/advisory-packet-v2.json');need(runtime_raw['status']=='PASS','Fresh runtime review failed');checked_pin_tree(runtime_raw)
 native_review=read('campaign-code/theory396/trajectory-policy/current-native-count-review-v1.json');checked_pin_tree(native_review)
 service_metadata_decision=read(registry['current_authority_decision']['path']);checked_pin_tree(registry['current_authority_decision']);checked_pin_tree(service_metadata_decision)
 runtime=current_runtime_counts(runtime_raw,native_review,read(runtime_raw['proposed_service_registry']['path']),registry,service_metadata_decision,registry['current_authority_decision'],pin('atlas-deltas/theory395/checked-source-services-v1.json'))
 need(public.get('current_configuration')==pin('theory396-search-current-v1.json')and public.get('current_manual')==pin('theory396-search-manual-v1.md'),'Actual final public review must pin current config/manual')
 need(public.get('native_entrypoint')==cfg['entrypoint']and public.get('current_entrypoint_rule_union')==capture['current_entrypoint_rule_union']and public.get('current_entrypoint_interface_union')==capture['current_entrypoint_interface_union'],'Postactivation public native route observations missing')
 nativecalls=public.get('native_invocations',[]);need(nativecalls and all(x['passed']is True for x in nativecalls),'Actual postactivation native invocations missing/failed')
 need({'positive','changed','partial','hostile'}<={x['case_class']for x in nativecalls},'Postactivation native valid/changed/partial/hostile coverage missing')
 for x in nativecalls:need(type(x['returncode'])is int and 'command'in x and {'path','bytes','sha256'}<=x['output'].keys(),'Native invocation must retain actual exit, command and output pin')
 assembly=read(role('record_assembly'));groups=assembly['work_groups'];worknums=[g['number']for g in groups];coords=read('theory396-coordinate-delta.json');need(coords['new_count']==len(coords['records']),'Coordinate serializer differs');coordinate_specification_check(read(current_inputs['coordinate_specification']),coords)
 counts=count_routing(contract,pub,capture,cfg,runtime,native,len(ids),len(rows),worknums,coords['new_count'])
 oldpub=read_pinned(R,capture['previous_publication']);need(pub['cumulative_reviewed_records']==oldpub['cumulative_reviewed_records']+len(ids)and pub['cumulative_scoped']==oldpub['cumulative_scoped']+len(ids)and pub['cumulative_pending']==oldpub['cumulative_pending'],'Written-library append counts differ')
 work_manifest=read('theory396-work-evidence-manifest-v1.json');work_manifest_check(work_manifest,capture['previous_work_manifest'],worknums);checked_pin_tree(work_manifest['parent'])
 effort=read(effort_path());zero(effort,'effort');need(effort['status']=='PASS','Effort failed');frac=Fraction(effort['protected_fraction']);need(frac==Fraction(str(effort['protected_implementation_units']))/Fraction(str(effort['total_substantive_units']))and frac>=Fraction(1,4),'Protected implementation below25% or arithmetic differs')
 halo=read('halo-deltas/theory396/manifest.json');need(set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}and halo['hard_gates_closed']==0,'Halo/gate authority changed')
 trajectory=read('campaign-code/theory396/trajectory-policy/evaluation-v1.json');trajectory_model=read('campaign-code/theory396/trajectory-policy/model-card-v1.json');trajectory_suite=read(trajectory['frozen_suite']['path'])
 for packet in (trajectory,trajectory_model,trajectory_suite):checked_pin_tree(packet)
 tc=current_trajectory_check(trajectory,trajectory_model,trajectory_suite,pin('campaign-code/theory396/trajectory-policy/evaluation-v1.json'))
 portfolio=read(role('successor_portfolio'));tests=portfolio['tests'];opening=read_pinned(R,opening_scope['complete_inputs']['portfolio']);oldtests=opening['tests'];oldids={t['id']for t in oldtests};carried={i for t in tests for i in t['predecessor_test_ids']}
 need(len(tests)==len({t['id']for t in tests})==portfolio['counts']['total_tests'],'Successor test identity count differs')
 need(len(oldids)==b['counts']['mandatory_tests']and oldids<=carried,'Inherited test identity dropped')
 need({i for t in tests for i in t['inherited_original_ordinals']}==set(range(1,b['counts']['mandatory_tests']+1)),'Inherited ordinals dropped')
 need({rid for t in tests for rid in t['consumes_record_ids']}==set(ids),'Successor does not consume exactly all current result IDs')
 need(successor['root_theory396_successor_test_portfolio']==roles['inputs']['successor_portfolio'] and successor['theory396_root_input_versions']==pin(D+'input-versions-v1.json'),'Complete successor role/portfolio pins differ')
 old_sources=read_pinned(R,opening['source_followups']);new_sources=read_pinned(R,portfolio['source_followups'])
 need(len(old_sources['source_actions'])==b['counts']['source_actions'] and len(old_sources['additional_source_followups'])==b['counts']['additional_source_followups'],'Opening source counts differ')
 validate_source_growth(old_sources,new_sources,opening['source_followups'],portfolio['source_followups'],ids,tests)
 need(successor['requested_campaign_count']==opening_scope['opening_evidence']['requested_campaign_count'] and successor['authorized_campaigns']==opening_scope['opening_evidence']['authorized_campaigns'] and successor['enclosing_goal_still_active'] is True,'Enclosing campaign goal changed')
 coverage=read(D+'complete-receiver-coverage-v1.json');need(coverage['root_adjudicated']is True and len(coverage['rows'])==partition['bindings'],'Root binding coverage absent')
 need(unique_pairs(coverage['rows'],'current coverage',True)==unique_pairs(read_pinned(R,opening_scope['operative_binding_view'])['operative_pairs'],'opening pairs'),'Exact binding set differs')
 ledger=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();prefix=b['ledger_prefix'];need(sha256(ledger[:prefix['bytes']]).hexdigest()==prefix['sha256']and len(ledger.splitlines())==con['closing_events'],'Ledger prefix/event count differs')
 frontier=read('discovery-frontier/manifest-v'+str(capture['next_manifest_version'])+'.json');need(frontier['event_prefix']==b['ledger_prefix'],'Opening manifest prefix differs')
 need(subprocess.run(['git','merge-base','--is-ancestor',b['repository_commit'],'HEAD'],cwd=R).returncode==0,'Baseline not ancestor')
 sizes=put(D+'final-artifact-size-check-v1.json',artifact_sizes(b['repository_commit']))
 paths=dict(baseline=BASELINE,root_input_versions=D+'input-versions-v1.json',root_mathematics=role('reviewed_mathematics'),root_adjudication=current_inputs['mathematical_adjudication'],coordinate_specification=current_inputs['coordinate_specification'],publication_contract=D+'publication-contract-v1.json',full_coverage=D+'complete-receiver-coverage-v1.json',local_debt=role('local_debt_lifecycle'),residual_handoff=role('residual_handoff'),protected_effort=effort_path(),publication='theory396-scoped-math-publication-v1.json',search='theory396-search-current-v1.json',manual='theory396-search-manual-v1.md',checked_services='atlas-deltas/theory396/checked-source-services-v1.json',source_context='theory396-source-context-manifest-v1.json',works='theory396-work-evidence-manifest-v1.json',halo='halo-deltas/theory396/manifest.json',trajectory='campaign-code/theory396/trajectory/manifest-v1.json',trajectory_evaluation='campaign-code/theory396/trajectory-policy/evaluation-v1.json',successor=SUCCESSOR,successor_test_portfolio=role('successor_portfolio'),campaign_goal=b['goal']['path'],local_completion=D+'local-binding-completion-v1.json',local_completion_review=LOCAL_REVIEW,public_validation=PUBLIC,official_closure=D+'official-closure-check-v1.json',official_successor=D+'official-successor-check-v1.json',closure_receipt_adapter='campaign-code/theory396/publication-engineering/closure-prep-v1/current_receipt_views_v2.py',closure_receipt_adapter_base='campaign-code/theory396/publication-engineering/closure-prep-v1/current_receipt_views_v1.py',runtime_review='campaign-code/theory396/runtime-review/advisory-packet-v2.json',native_count_review='campaign-code/theory396/trajectory-policy/current-native-count-review-v1.json',trajectory_model_card='campaign-code/theory396/trajectory-policy/model-card-v1.json',trajectory_suite=trajectory['frozen_suite']['path'],closure_implementation=str(Path(__file__).resolve().relative_to(R)))
 out=dict(schema='Theory396CampaignValidation-v1',status='PASS-WITH-EXPLICIT-GUARDS',automatic_promotions=0,baseline_commit=b['repository_commit'],ledger_events=con['closing_events'],current_library=pub['cumulative_reviewed_records'],current_scoped=pub['cumulative_scoped'],current_pending=pub['cumulative_pending'],source_actions=b['counts']['source_actions'],successor_tests=len(tests),successor_contexts=b['counts']['contexts'],paper_execution_fraction=str(frac),all_individual_artifacts_under100MB=True,final_size_check=sizes,coverage_authority='Receiver-specific prospective investigations and literal residuals; not independent proofs or broad closures.',goal_complete=False,enclosing_goal_still_active=True,requested_campaign_count=opening_scope['opening_evidence']['requested_campaign_count'],successor_campaign=NEXT)
 for part in (partition,counts,pc,tc,{k:pin(p)for k,p in paths.items()}):
  need(not(out.keys()&part.keys()),'Duplicate closure report keys');out.update(part)
 print(json.dumps(dict(status=out['status'],validation=put(VALIDATION,out),applied=APPLY)))

def prepare_closure():
 v=verified_validation();capture=load_capture();commits=git('rev-list','--reverse',read(BASELINE)['repository_commit']+'..HEAD').splitlines();need(len(commits)>=3,'Coherent phase commits required')
 closure=put('theory396-closure-v1.json',dict(schema='Theory396CampaignClosureGate-v1',status='Validated campaign scope; enclosing synthesis commit, actual clean observation and documentary push still required.',adjudicated_by='root',validation=pin(VALIDATION),full_successor=pin(SUCCESSOR),successor_instructions=pin('next-campaign-after-theory396-v1.md'),synthesis=pin('theory396-synthesis-v1.md'),semantic_phase_commits=commits,all_broad_original_parents_pending=True,complete_by_enclosing_synthesis_commit=True,actual_commit_and_clean_check_pending=True,automatic_promotions=0,goal_complete=False,enclosing_goal_still_active=True))
 op='discovery-frontier/manifest-v'+str(capture['next_manifest_version'])+'.json';cp='discovery-frontier/manifest-v'+str(capture['next_manifest_version']+1)+'.json';manifest=read(op)
 manifest.update(schema='ResearchFrontierManifest-v'+str(capture['next_manifest_version']+1),parent_manifest=pin(op),status='Validated Theory396 closure; actual clean documentary push pending; goal remains active.',event_count=v['ledger_events'],event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),executed_scope=pin('campaign-code/theory396/executed-scope-v1.json'),successor=pin(SUCCESSOR),new_completed_scoped_clauses=v['scoped_records'],closure=closure,complete_campaign_claimed=False,closure_validation=pin(VALIDATION),goal_complete=False)
 mp=put(cp,manifest);pointer=read('research-frontier-current.json')
 refs={'root_input_versions':D+'input-versions-v1.json','active_execution_scope':'campaign-code/theory396/executed-scope-v1.json','active_publication':'theory396-scoped-math-publication-v1.json','checked_source_services':'atlas-deltas/theory396/checked-source-services-v1.json','commitment_scope':SUCCESSOR,'complete_new_discovery_frontier':'theory396-discovery-backlog-v1.json','current_blind_adjudication':'campaign-code/theory396/root/blind-adjudication-v1.json','current_local_debt_lifecycle':input_path('local_debt_lifecycle'),'current_manual':'theory396-search-manual-v1.md','current_receiver_coverage':D+'complete-receiver-coverage-v1.json','current_residual_handoff':input_path('residual_handoff'),'current_trajectory':'campaign-code/theory396/trajectory/manifest-v1.json','final_root_adjudication':'theory396-commitment-adjudication-v1.json','operational_search':'theory396-search-current-v1.json','protected_effort':effort_path(),'scope':'next-campaign-after-theory396-v1.md','current_synthesis':'theory396-synthesis-v1.md','current_validation':VALIDATION,'current_manual_validation':PUBLIC}
 for key in ['current_scope_qualification','current_search_deployment_repair']:
  if key in pointer:pointer['inherited_theory395_'+key]=pointer.pop(key)
 pointer.update({k:pin(p)for k,p in refs.items()});pointer.update(frontier_manifest=mp,campaign_closure=closure,campaign_goal=read(BASELINE)['goal'],requested_campaign_count=read_pinned(R,read(BASELINE)['execution_scope'])['opening_evidence']['requested_campaign_count'],active_campaign_status='validated-awaiting-clean-closure',status='Theory396 validated; complete Theory397 scope conserved. Clean synthesis observation and documentary push remain.',next_campaign_opened=False,campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True,validate='python3 apoly/research_commitments.py validate --scope '+SUCCESSOR)
 put('research-frontier-current.json',pointer,mutable=True);print(json.dumps(dict(status='CLOSURE-READY',closure=closure,goal_complete=False)))
def observe_clean():
 status=git('status','--porcelain');need(not status,'Working tree is not clean');verified_validation();head=git('rev-parse','HEAD');path='campaign-code/theory396/actual-clean-closure-v1.json';need(not(R/path).exists(),'Actual clean receipt already exists; inspect rather than rewrite')
 receipt=put(path,dict(schema='ActualCleanCampaignClosure-v1',campaign=C,clean_tree=True,status_porcelain=status,synthesis_commit=head,observed_utc=datetime.now(timezone.utc).isoformat(),validation=pin(VALIDATION),closure=pin('theory396-closure-v1.json'),complete_successor=pin(SUCCESSOR),next_campaign_unopened=True,automatic_promotions=0,goal_complete=False,enclosing_goal_still_active=True,documentary_commit_and_regular_push_still_required=True))
 pointer=read('research-frontier-current.json');pointer.update(active_campaign_status='actual-clean-closed',status='Actual clean Theory396 synthesis observed; documentary commit, ordinary push and actual remote equality still required. Theory397 unopened.',actual_clean_closure=receipt,actual_Theory396_clean_closure=receipt,next_campaign_opened=False,campaign_scope_achieved=True,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True);put('research-frontier-current.json',pointer,mutable=True)
 print(json.dumps(dict(status='ACTUAL-CLEAN-CLOSURE-OBSERVED',receipt=receipt,synthesis_commit=head,goal_complete=False)))
def merge_final_report(s,result,**metadata):
 """Merge equal shared predicates; reject any conflicting report field."""
 need(all(s[k]==result[k] for k in s.keys()&result.keys()),'Conflicting final-state fields')
 merged={**s,**result}
 need(not(merged.keys()&metadata.keys()),'Metadata shadows final-state field')
 return {**metadata,**merged}
def verify_final():
 need(not git('status','--porcelain'),'Working tree is not clean');v=verified_validation();path='campaign-code/theory396/actual-clean-closure-v1.json';a=read(path)
 need(a['campaign']==C and a['clean_tree']is True and a['validation']==pin(VALIDATION)and a['closure']==pin('theory396-closure-v1.json')and a['complete_successor']==pin(SUCCESSOR),'Actual clean receipt differs')
 need(read(D+'official-closure-check-v1.json')['status']==read(D+'official-successor-check-v1.json')['status']=='PASS'and v['successor']==pin(SUCCESSOR),'Official successor/closure differs')
 head=git('rev-parse','HEAD');upstream=git('rev-parse','@{upstream}');branch=git('symbolic-ref','--quiet','--short','HEAD');remote=git('config','--get','branch.'+branch+'.remote');merge=git('config','--get','branch.'+branch+'.merge')
 need(remote and remote!='.'and merge.startswith('refs/heads/'),'Real tracked remote required');ls=git('ls-remote','--exit-code',remote,merge).splitlines();need(len(ls)==1,'Ambiguous remote branch');remote_head,remote_ref=ls[0].split();need(remote_ref==merge,'Remote ref differs')
 committed=subprocess.check_output(['git','show','HEAD:'+path],cwd=R)==(R/path).read_bytes()
 ancestor=lambda c:subprocess.run(['git','merge-base','--is-ancestor',c,head],cwd=R).returncode==0
 s=dict(campaign=C,successor_campaign=NEXT,clean_tree=not git('status','--porcelain'),actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=committed,baseline_is_ancestor=ancestor(read(BASELINE)['repository_commit']),synthesis_is_ancestor=ancestor(a['synthesis_commit']),head=head,upstream_head=upstream,remote_head=remote_head,automatic_promotions=0)
 result=final_state_assertions(s);artifact_sizes(read(BASELINE)['repository_commit'],clean=True)
 print(json.dumps(merge_final_report(s,result,schema='Theory396ActualFinalReadiness-v2',status='PASS',final_check_implementation=pin(str(Path(__file__).resolve().relative_to(R))),actual_clean_receipt=pin(path),validation=pin(VALIDATION),complete_successor=pin(SUCCESSOR),campaign_goal=read(BASELINE)['goal'],remote=remote,remote_branch=merge,observed_utc=datetime.now(timezone.utc).isoformat(),tool_goal_mutations=0,repository_writes=0),sort_keys=True,indent=2))

def missing():
 from input_versions_v1 import MAP,conventional_paths
 paths=[BASELINE,MAP,D+'publication-contract-v1.json',D+'continuity-conservation-v1.json',D+'official-closure-check-v1.json',D+'official-successor-check-v1.json',D+'local-binding-completion-v1.json',LOCAL_REVIEW,PUBLIC,SUCCESSOR,'theory396-scoped-math-publication-v1.json','theory396-search-current-v1.json','theory396-search-manual-v1.md']
 if(R/MAP).exists():paths += [r['path']for r in read(MAP)['inputs'].values()]
 else:paths += list(conventional_paths().values())
 return dict(schema='Theory396ClosureMissingInputs-v1',status='GUIDANCE-NOT-VALIDATION',missing=[p for p in paths if not(R/p).exists()],required_public_schema='campaign-code/theory396/closure-prep/public-review-contract-v1.json',automatic_promotions=0,repository_writes=0)

if __name__=='__main__':
 p=argparse.ArgumentParser(description='Read-only by default; --apply permits root documentary serialization only. Never commits, pushes, changes goals or opens Theory397.')
 p.add_argument('stage',choices=['missing','validate','prepare-closure','observe-clean','verify-final']);p.add_argument('--apply',action='store_true');a=p.parse_args()
 need(not a.apply or a.stage in {'validate','prepare-closure','observe-clean'},'--apply not supported for read-only stage')
 APPLY=a.apply
 try:
  if a.stage=='missing':print(json.dumps(missing(),indent=2))
  else:{'validate':validate,'prepare-closure':prepare_closure,'observe-clean':observe_clean,'verify-final':verify_final}[a.stage]()
  if PLANNED:print(json.dumps(dict(status='PREVIEW-ONLY',planned_outputs=[pin(p)for p in PLANNED],repository_writes=0),indent=2))
 except (ValueError,KeyError,FileNotFoundError) as e:
  print(json.dumps(dict(status='BLOCKED',reason=str(e),goal_complete=False,automatic_promotions=0)),file=sys.stderr);sys.exit(2)
