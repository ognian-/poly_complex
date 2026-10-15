"""Root-only Theory419 closure gates; preparation and import perform no mutation.

The helper validates evidence and writes documentary closure receipts only when
explicitly invoked by root. It never pushes, commits, opens Theory420 or calls
the goal tool. Prospective binding investigations are not independent proofs.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from datetime import datetime,timezone
import argparse,json,os,re,subprocess,sys,tempfile,gzip
R=next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir()and(p/'AGENTS.md').is_file())
C=419;NEXT=420;APPLY=False;PLANNED={};D='campaign-code/theory419/root/'
BASELINE='theory419-baseline.json';VALIDATION='theory419-validation-v1.json'
SUCCESSOR='planning/after-theory419/scope-v1.json'
PUBLIC='campaign-code/theory419/review-publication-final/review-v1.json'
LOCAL_REVIEW='campaign-code/theory419/review-continuity-independent/local-binding-review-v1.json'
CAP=100_000_000
sys.path.insert(0,str(R/'campaign-code/theory419/publication-prep'))
from campaign_context_v2 import load_baseline, load_capture,validate_baseline,read_pinned
from input_versions_v1 import validate_input_versions,input_path
from compact_questions_v1 import context_inventory,current_contexts, resolve_questions,preserve_successor_history
sys.path.insert(0,str(R/'campaign-code/theory419/publication-engineering'))
sys.path.insert(0,str(R/'campaign-code/theory419/publication-engineering'))
from closure_receipt_views_v1 import changed_paths
from publication_evidence_v2 import ADOPTION,load_adoption,native_bridge,trajectory_v2_check,expected_native_counts
from whole_binding_closure_v1 import exact_partition,validate_admission,validate_lifecycle
sys.path.insert(0,str(R/'campaign-code/theory419/publication-engineering'))
from derive_context_counts_v1 import derive_counts
from review_count_view_v2 import review_count_view
from compact_ledger_events_v1 import validate_suffix, expand_event
from ledger_encoding_admission_v1 import validate_ledger_encoding_admission

def need(ok,why):
 if not ok:raise ValueError(why)
def read(p):
 raw=(R/p).read_bytes();return json.loads(gzip.decompress(raw)if p.endswith('.gz')else raw)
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
def final_state_assertions(s):
 """Pure actual-clean/documentary-push predicate, exercised by hostile fixtures."""
 need(s['campaign']==C and s['successor_campaign']==NEXT,'Wrong campaign')
 for k in ['clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor']:
  need(s[k]is True,'Missing final condition: '+k)
 need(type(s['head'])is str and re.fullmatch('[0-9a-f]{40}',s['head'])is not None,'Malformed HEAD')
 need(s['head']==s['upstream_head']==s['remote_head'],'HEAD/upstream/actual remote differ')
 zero(s,'final state')
 return dict(campaign_scope_achieved=True,goal_scope_achieved=False,eligible_for_tool_goal_completion=False,goal_complete=False,enclosing_goal_still_active=True,enclosing_goal_completion_requires_aggregate_review=True,automatic_promotions=0)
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
 path='campaign-code/theory419/root/source-growth-admission-v1.json'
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
  changed=changed_paths(R,base)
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
 x=read(VALIDATION);need(x['status']=='PASS-WITH-EXPLICIT-GUARDS'and x['goal_complete']is False,'Invalid campaign validation');checked_pin_tree(x)
 contract=read(x['publication_contract']['path']);decisions=read(contract['root_publication_decisions']['path'])
 checked_pin_tree(contract['root_publication_decisions'])
 roles=read(x['root_input_versions']['path'])['inputs'];baseline=load_baseline();opening=read(baseline['execution_scope']['path'])
 validate_admission(decisions,roles['selected_records'],opening['operative_binding_view'],read,checked_pin_tree)
 return x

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

def runtime_with_native_counts(runtime,native_review,public,capture,evidence_adoption):
 """Copy six verified native counts into an otherwise unchanged service view."""
 need(runtime.get('schema')=='Theory419CandidateRuntimeAdmissionReview-v1'and runtime.get('status')=='PASS','Unexpected checked-service runtime review')
 need(native_review.get('schema')=='Theory419NativeAPIReview-v1'and native_review.get('status')=='PASS','Unexpected separate native review')
 # One sealed corrected-Mellin response omits native_source_port. Its exact
 # checked contract says false. Project only this absent metadata field after
 # checking the raw response pin; all arithmetic/output bytes remain unchanged.
 probes=read(native_review['native_probes']['path'])
 targets=[p for p in probes['probes'] if p['service']=='t419-corrected-noninteger-mellin-checked-v1']
 need(len(targets)==1,'Exact corrected Mellin native-boundary observation required')
 target=targets[0]['actual_response']
 contracts=read(evidence_adoption['roles']['root_contracts']['path'])
 declared=[s for s in contracts['services'] if s['id']=='t419-corrected-noninteger-mellin-checked-v1']
 need(len(declared)==1 and declared[0]['native_source_port']is False and declared[0]['native_composable']is False,'Corrected Mellin contract cannot grant native authority')
 def native_response_metadata_view(path):
  value=read(path)
  if path!=target['path']:return value
  need(pin(path)==target,'Raw corrected Mellin response changed')
  need(value.get('schema')=='Theory419NonintegerMellinResponse-v1' and value.get('certificate_version')==2 and value.get('native_composable')is False,'Unrecognized corrected Mellin response metadata')
  if 'native_source_port'in value:
   need(value['native_source_port']is False,'Mellin response contradicts nonnative contract');return value
  return dict(value,native_source_port=False)
 native_bridge(native_response_metadata_view,pin,evidence_adoption,runtime,native_review,capture)
 for value,label in [(runtime,'runtime'),(native_review,'native review'),(public,'actual public')]:zero(value,label)
 from publication_evidence_v2 import same_frozen_content
 same_frozen_content(native_review['frozen_configuration'],capture['current_search'],pin,'Native configuration');same_frozen_content(native_review['frozen_manual'],capture['current_manual'],pin,'Native manual')
 need(evidence_adoption['roles']['runtime']==pin(evidence_adoption['roles']['runtime']['path']),'Native/service bridge lacks exact sealed runtime')
 expected=expected_native_counts(evidence_adoption,read,pin,capture)
 out=dict(runtime)
 for key,value in expected.items():
  need(type(value)is int and type(native_review.get(key))is int and native_review[key]==value,'Separate native count differs from capture: '+key)
  need(type(public.get(key))is int and public[key]==value,'Actual public native count differs: '+key)
  if key in runtime:need(type(runtime[key])is int and runtime[key]==value,'Conflicting sealed service-runtime native count: '+key)
  out[key]=value
 local_component=native_review.get('supporting_engine_component')
 if local_component is None:
  # Current zero-addition observation retains the exact preceding engine review.
  # Project only its component label; do not alter the sealed observation.
  need(expected['new_native_rules']==expected['new_native_interfaces']==0,'Missing component label cannot accompany native additions')
  inherited_ref=native_review['inherited_native_review'];need(pin(inherited_ref['path'])==inherited_ref,'Inherited supporting-engine review changed')
  inherited=read(inherited_ref['path']);cfg=read(capture['current_search']['path'])
  local_component=inherited.get('supporting_engine_component')
  need(local_component=='PrincipalProduct417' and cfg['native_principal_product_extension']['component']==local_component,'Unchanged actual supporting engine must be PrincipalProduct417')
  for field in ('local_supporting_engine_rules','local_supporting_engine_interfaces'):
   need(type(inherited.get(field))is int and inherited[field]==native_review[field],'Retained supporting-engine count changed')
 need(local_component in ('PrincipalProduct417','RecorderContinuation114_416','RecorderPrincipal415','Euler389'),'Explicit supporting engine component required')
 for left,right in [('local_supporting_engine_rules','local_'+local_component+'_supporting_engine_rules'),('local_supporting_engine_interfaces','local_'+local_component+'_supporting_engine_interfaces')]:
  need(type(native_review.get(left))is int and type(public.get(right))is int and native_review[left]==public[right],'Supporting engine count disagrees with actual public review')
 need({k:v for k,v in out.items()if k not in expected}=={k:v for k,v in runtime.items()if k not in expected},'Native projection changed another service-runtime field')
 return out

def qualified_coverage_counts(q,coverage,qualified,historical,opening,lifecycle,admission):
 """Reconstruct actual occurrence partitions; bindings are not context counts."""
 need(q.get('schema')in ('Theory419CoverageCountSemanticsQualification-v1','Theory419CoverageCountSemanticsQualification-v2')and q.get('status')=='PASS','Unexpected coverage count qualification')
 need(q.get('root_adjudicated')is True and q.get('adjudicated_by')=='root','Root count qualification required')
 zero(q,'count qualification');zero(coverage,'historical coverage');zero(qualified,'qualified coverage')
 need(q.get('all_rows_and_mathematical_claims_unchanged')is True and q.get('root_adoption_status_qualified')is True,'Qualification must preserve mathematics and resolve adoption metadata')
 need(qualified.get('root_adjudicated')is True and qualified.get('root_adoption_required')is False,'Qualified coverage root authority differs')
 need(qualified.get('rows')==coverage['rows'],'Qualified coverage changed mathematical rows')
 counts=derive_counts(historical,coverage,opening,admission,lifecycle)
 mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts',
  'completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts',
  'newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts',
  'opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts',
  'successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'}
 for key,source in mapping.items():need(type(q.get(key))is int and q[key]==counts[source],'Count qualification disagrees with actual occurrence partition: '+key)
 old_header={k:coverage.get(k)for k in ('active_contexts','completed_input_contexts')}
 corrected=dict(active_contexts=counts['opening_investigated_contexts'],completed_input_contexts=counts['inherited_completed_contexts'])
 need(q['original_investigation_header']==old_header and q['qualified_investigation_header']==corrected,'Coverage header qualification differs')
 need(q['header_correction_required']is (old_header!=corrected),'Count qualification invents or hides a header correction')
 expected=dict(coverage)
 expected.update(corrected)
 expected.update(root_adoption_required=False,original_coverage=q['coverage'],
  count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',
  inherited_completed_contexts=counts['inherited_completed_contexts'],newly_completed_contexts=counts['new_completed_contexts'],
  opening_investigation_bindings=counts['opening_investigated_bindings'],opening_investigation_contexts=counts['opening_investigated_contexts'],
  completed_local_bindings=counts['successor_completed_bindings'],successor_completed_contexts=counts['successor_completed_contexts'],
  successor_pending_bindings=counts['successor_pending_bindings'],successor_pending_contexts=counts['successor_active_contexts'])
 if q['qualified_coverage']==q['coverage']:
  need(old_header==corrected and qualified==coverage,'Unchanged qualification hides a required count correction')
 else:
  need(qualified==expected,'Qualified coverage differs beyond declared count/adoption metadata')
 need(counts['successor_active_contexts']+counts['successor_completed_contexts']==counts['historical_contexts'],'Successor context partition does not exhaust history')
 return counts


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
 from native_admission_v5 import installed_configuration_counts
 aggregate=installed_configuration_counts(config,contract,native,capture,read,pin)
 for key in ('new_native_rules','new_native_interfaces'):
  need(contract[key]==publication[key]==runtime[key],'Native addition count differs: '+key)
 source=(capture['native_rules'],capture['native_interfaces'])
 need((runtime['inherited_Source_rules'],runtime['inherited_Source_interfaces'])==source,'Runtime Source counts differ')
 union=(aggregate['current_entrypoint_rule_union'],aggregate['current_entrypoint_interface_union'])
 need((runtime['current_entrypoint_rule_union'],runtime['current_entrypoint_interface_union'])==union,'Current entrypoint union differs')
 return dict(scoped_records=record_count,checked_services_total=service_count,inherited_checked_services=capture['previous_checked_service_count'],new_checked_services=contract['new_checked_services'],native_rules=source[0],native_interfaces=source[1],current_entrypoint_rule_union=union[0],current_entrypoint_interface_union=union[1],new_native_rules=contract['new_native_rules'],new_native_interfaces=contract['new_native_interfaces'],work_count=len(work_numbers),coordinate_count=coordinate_count)

def trajectory_check(t):
 return trajectory_v2_check(t,read,pin)

def work_manifest_check(manifest,previous_manifest_pin,work_numbers):
 """Campaign work manifests append by exact parent pin, without duplicating old rows."""
 zero(manifest,'work manifest')
 need(manifest['parent']==previous_manifest_pin,'Work manifest predecessor pin differs')
 rows=manifest['works'];need(type(rows)is list and len(rows)==len(work_numbers),'New work count differs')
 paths=[r['path']for r in rows]
 need(len(paths)==len(set(paths))and set(paths)=={f'work-{n}.md'for n in work_numbers},'New work identities differ')
 return True

def independent_review_path(contract,selected_ref,opening_ref):
 decisions_ref=contract['root_publication_decisions'];checked_pin_tree(decisions_ref);decisions=read(decisions_ref['path'])
 ref=decisions['local_binding_independent_review']
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact independent binding-review pin required')
 need(re.fullmatch(r'campaign-code/theory419/review-(?:publication|continuity|continuity-independent)/[a-z0-9-]+-v[1-9][0-9]*\.json',ref['path'])is not None,'Wrong independent binding-review role')
 need(pin(ref['path'])==ref,'Adopted independent binding review changed')
 review_count_view(read(ref['path']),ref,opening_ref,selected_ref,read,pin)
 return ref['path']

def validate():
 need(__debug__,'Use ordinary Python')
 roles=validate_input_versions(R);role=lambda k:roles['inputs'][k]['path']
 b=load_baseline();capture=load_capture();validate_baseline(read(BASELINE),capture);opening_scope=read_pinned(R,b['execution_scope']);opening_questions=resolve_questions(opening_scope)
 selected=read(role('selected_records'));contract=read(D+'publication-contract-v1.json');pub=read('theory419-scoped-math-publication-v1.json');current_inputs=current_documentary_inputs(contract)
 lifecycle=read(role('local_debt_lifecycle'));con=read(D+'continuity-conservation-v1.json');closure=read(D+'official-closure-check-v1.json');successcheck=read(D+'official-successor-check-v1.json');local=read(D+'local-binding-completion-v1.json');review_path=independent_review_path(contract,roles['inputs']['selected_records'],opening_scope['operative_binding_view']) if not local.get('independent_review')else local['independent_review']['path'];review=read(review_path)
 # Root decision and later independent review are separate mandatory inputs, pinned below.
 review_counted,review_count_projection=review_count_view(review,pin(review_path),opening_scope['operative_binding_view'],roles['inputs']['selected_records'],read,pin)
 schema_review=read('campaign-code/theory419/review-continuity-independent/closure-schema-review-v1.json');need(schema_review['status']=='PASS-ADVISORY' and schema_review['automatic_promotions']==0,'Independent review-schema qualification failed');checked_pin_tree(schema_review)
 partition=exact_partition(read_pinned(R,opening_scope['local_debt_lifecycle']),lifecycle,read_pinned(R,opening_scope['operative_binding_view']),read_pinned(R,con['operative_view']),local,review_counted,read(role('residual_decisions')))
 decisions_ref=contract['root_publication_decisions'];checked_pin_tree(decisions_ref);decisions=read(decisions_ref['path'])
 admission=validate_admission(decisions,pin(role('selected_records')),opening_scope['operative_binding_view'],read,checked_pin_tree)
 need(local.get('binding_completion_admission')==decisions.get('binding_completion_admission'),'Local decision does not pin current root admission')
 validate_lifecycle(read_pinned(R,opening_scope['local_debt_lifecycle'])['completed_bindings'],lifecycle['completed_bindings'],admission)
 need(partition['parents']==b['counts']['parents'],'Parent set count changed')
 need(partition['bindings']+partition['new_whole_binding_closures']==b['counts']['bindings'],'Opening/successor binding partition differs')
 need(partition['completed_inputs']==b['counts']['completed_inputs']+partition['new_whole_binding_closures'],'Completed input append count differs')
 need(con['inherited_facets']==b['counts']['facets'] and con['inherited_bindings']==b['counts']['bindings'],'Opening counts changed')
 for x,name in [(selected,'selected'),(contract,'contract'),(pub,'publication'),(con,'conservation'),(closure,'official closure'),(successcheck,'official successor')]:zero(x,name)
 need(selected['root_adjudicated']is True and contract['root_adjudicated']is True,'Root admission missing')
 need(closure['status']==successcheck['status']==con['status']=='PASS','Official closure/successor/conservation failed')
 successor=read(SUCCESSOR);preserve_successor_history(opening_scope,successor);pending=closure['pending'];need(len(pending)==len(set(pending))==partition['parents']and set(pending)=={q['commitment_id']for q in successor['questions']},'Pending parent set differs')
 need(successcheck['pending']==partition['parents']and successcheck['all_pending_in_scope']is True,'Successor pending coverage differs')
 need(closure['attempted']==con['partial_attempts']==partition['parents'],'Attempt parent count differs')
 need(con['opening_events']==b['ledger_events']and con['closing_events']==con['opening_events']+con['partial_attempts']+con['change_events'],'Ledger event accounting differs')
 need(con['inherited_contexts']==con['successor_contexts']==b['counts']['contexts'],'Context conservation differs')
 successor_pairs=unique_pairs(read_pinned(R,con['operative_view'])['operative_pairs'],'Successor active pairs')
 active_contexts=sum(1 for q in opening_questions for f in current_contexts(q)if(q['commitment_id'],f['facet_id'])in successor_pairs)
 need(con['successor_active_contexts']==active_contexts,'Active context count differs from exact retained partition')
 need(con['literal_actions_preserved']==b['counts']['source_actions']and con['ledger_prefix_preserved']is True and con['all_context_prefixes_preserved']is True,'Source/history conservation differs')
 need(con['successor_bindings']==partition['bindings']and con['successor_facets']==partition['facets']and con['completed_local_bindings']==partition['completed_inputs'],'Successor partition differs')
 need(successor['successor_campaign']==NEXT and successor['successor_opened']is False and successor['goal_complete']is False,'Successor opened or goal prematurely complete')
 ids=[r['id']for r in selected['records']];need(len(ids)==len(set(ids))==lifecycle['new_completed_scoped_clauses'],'Scoped record identities differ')
 registry=read('atlas-deltas/theory419/checked-source-services-v1.json');old=read_pinned(R,b['checked_services']);rows=registry['services'];oldrows=old['services']
 need(rows[:len(oldrows)]==oldrows and len(rows)==len({r['id']for r in rows}),'Inherited service prefix changed or duplicates')
 need(registry['receiver_qualifications']==old['receiver_qualifications']and registry['required_qualification_service_ids']==old['required_qualification_service_ids'],'Inherited service qualifications changed')
 public=read(PUBLIC);pc=public_review_counts(public,{r['id']for r in rows[len(oldrows):]},pub);need(public['checked_services_discovered']==len(rows),'Public service count differs');checked_pin_tree(public)
 cfg=read('theory419-search-current-v1.json');need((R/'search-current.json').read_bytes()==(R/'theory419-search-current-v1.json').read_bytes()and(R/'search-manual.md').read_bytes()==(R/'theory419-search-manual-v1.md').read_bytes(),'Live aliases differ from immutable snapshots')
 sys.path.insert(0,str(R/'apoly'));from checked_source_service_qualified import load as load_checked
 admitted,_,_,_=load_checked(str(R/'search-current.json'));need(admitted==rows,'Actual public qualified service loader differs')
 from native_admission_v5 import validate_native
 native=validate_native(contract)
 evidence_adoption=load_adoption(read,pin);need(contract['publication_evidence_adoption']==pin(ADOPTION),'Closure must consume the exact root evidence adoption')
 runtime=read(evidence_adoption['roles']['runtime']['path']);need(runtime['status']=='PASS','Fresh runtime review failed');checked_pin_tree(runtime)
 native_review=read(evidence_adoption['roles']['native']['path']);checked_pin_tree(native_review)
 runtime_count_view=runtime_with_native_counts(runtime,native_review,public,capture,evidence_adoption)
 need(public.get('current_configuration')==pin('theory419-search-current-v1.json')and public.get('current_manual')==pin('theory419-search-manual-v1.md'),'Actual final public review must pin current config/manual')
 need(public.get('native_entrypoint')==cfg['entrypoint']and public.get('current_entrypoint_rule_union')==runtime_count_view['current_entrypoint_rule_union']and public.get('current_entrypoint_interface_union')==runtime_count_view['current_entrypoint_interface_union'],'Postactivation public native route observations missing')
 nativecalls=public.get('native_invocations',[]);need(nativecalls and all(x['passed']is True for x in nativecalls),'Actual postactivation native invocations missing/failed')
 need({'positive','changed','partial','hostile'}<={x['case_class']for x in nativecalls},'Postactivation native valid/changed/partial/hostile coverage missing')
 for x in nativecalls:need(type(x['returncode'])is int and 'command'in x and {'path','bytes','sha256'}<=x['output'].keys(),'Native invocation must retain actual exit, command and output pin')
 assembly=read(role('record_assembly'));groups=assembly['work_groups'];worknums=[g['number']for g in groups];coords=read('theory419-coordinate-delta.json');need(coords['new_count']==len(coords['records']),'Coordinate serializer differs');coordinate_specification_check(read(current_inputs['coordinate_specification']),coords)
 counts=count_routing(contract,pub,capture,cfg,runtime_count_view,native,len(ids),len(rows),worknums,coords['new_count'])
 oldpub=read_pinned(R,capture['previous_publication']);need(pub['cumulative_reviewed_records']==oldpub['cumulative_reviewed_records']+len(ids)and pub['cumulative_scoped']==oldpub['cumulative_scoped']+len(ids)and pub['cumulative_pending']==oldpub['cumulative_pending'],'Written-library append counts differ')
 work_manifest=read('theory419-work-evidence-manifest-v1.json');work_manifest_check(work_manifest,capture['previous_work_manifest'],worknums);checked_pin_tree(work_manifest['parent'])
 effort=read(effort_path());zero(effort,'effort');need(effort['status']=='PASS','Effort failed');frac=Fraction(effort['protected_fraction']);need(frac==Fraction(str(effort['protected_implementation_units']))/Fraction(str(effort['total_substantive_units']))and frac>=Fraction(1,4),'Protected implementation below25% or arithmetic differs')
 halo=read('halo-deltas/theory419/manifest.json');need(set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}and halo['hard_gates_closed']==0,'Halo/gate authority changed')
 trajectory=read(evidence_adoption['roles']['evaluation']['path']);tc=trajectory_check(trajectory)
 portfolio=read(role('successor_portfolio'));tests=portfolio['tests'];opening=read_pinned(R,capture['inputs']['portfolio']);opening_tests=read_pinned(R,capture['current_execution_test_portfolio']);oldtests=opening_tests['tests'];oldids={t['id']for t in oldtests};carried={i for t in tests for i in t['predecessor_test_ids']}
 need(len(tests)==len({t['id']for t in tests})==portfolio['counts']['total_tests'],'Successor test identity count differs')
 need(len(oldids)==b['counts']['mandatory_tests']and oldids<=carried,'Inherited test identity dropped')
 need({i for t in tests for i in t['inherited_original_ordinals']}==set(range(1,b['counts']['mandatory_tests']+1)),'Inherited ordinals dropped')
 need({rid for t in tests for rid in t['consumes_record_ids']}==set(ids),'Successor does not consume exactly all current result IDs')
 need(successor['root_theory419_successor_test_portfolio']==roles['inputs']['successor_portfolio'] and successor['theory419_root_input_versions']==pin(D+'input-versions-v1.json'),'Complete successor role/portfolio pins differ')
 old_sources=read_pinned(R,opening['source_followups']);new_sources=read_pinned(R,portfolio['source_followups'])
 need(len(old_sources['source_actions'])==b['counts']['source_actions'] and len(old_sources['additional_source_followups'])==b['counts']['additional_source_followups'],'Opening source counts differ')
 validate_source_growth(old_sources,new_sources,opening['source_followups'],portfolio['source_followups'],ids,tests)
 need(successor['requested_campaign_count']==opening_scope['requested_campaign_count'] and successor['authorized_campaigns']==opening_scope['authorized_campaigns'] and successor['enclosing_goal_still_active'] is True,'Enclosing campaign goal changed')
 coverage=read(D+'complete-receiver-coverage-v1.json.gz');need(coverage['root_adjudicated']is True and len(coverage['rows'])==b['counts']['bindings'],'Root binding coverage absent')
 need(unique_pairs(coverage['rows'],'current coverage',True)==unique_pairs(read_pinned(R,opening_scope['operative_binding_view'])['operative_pairs'],'opening pairs'),'Exact binding set differs')
 count_qualification=read(D+'count-semantics-qualification-v1.json');checked_pin_tree(count_qualification)
 need(count_qualification['coverage']==pin(D+'complete-receiver-coverage-v1.json.gz')and count_qualification['qualified_coverage']==pin(count_qualification['qualified_coverage']['path']),'Current coverage qualification pins differ')
 need(count_qualification['historical_context_inventory']==opening_scope['complete_inputs']['historical_contexts']and count_qualification['discussion_context_addendum']==context_inventory(opening_scope)['discussion_context_addendum']and count_qualification['opening_operative_view']==opening_scope['operative_binding_view'],'Count qualification opening context inputs differ')
 need(count_qualification['local_debt_lifecycle']==roles['inputs']['local_debt_lifecycle']and count_qualification['binding_completion_admission']==decisions['binding_completion_admission'],'Count qualification current admission/lifecycle differs')
 qualified_coverage=read(count_qualification['qualified_coverage']['path'])
 context_semantics=qualified_coverage_counts(count_qualification,coverage,qualified_coverage,context_inventory(opening_scope),read_pinned(R,opening_scope['operative_binding_view']),lifecycle,admission)
 need(context_semantics['opening_investigated_bindings']==b['counts']['bindings']and context_semantics['historical_contexts']==b['counts']['contexts'],'Reconstructed opening counts differ')
 need(context_semantics['successor_pending_bindings']==partition['bindings']and context_semantics['successor_pending_facets']==partition['facets']and context_semantics['successor_completed_bindings']==partition['completed_inputs'],'Reconstructed binding counts differ from exact closure partition')
 need(context_semantics['successor_active_contexts']==con['successor_active_contexts'],'Reconstructed pending context count differs from conservation')

 ledger=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();prefix=b['ledger_prefix'];need(sha256(ledger[:prefix['bytes']]).hexdigest()==prefix['sha256']and len(ledger.splitlines())==con['closing_events'],'Ledger prefix/event count differs')
 original_prefix=ledger[:prefix['bytes']];encoding_admission=validate_ledger_encoding_admission(read,pin,original_prefix)
 proposal_pin=pin(D+'ledger-append-proposal-v1.json');encoded_events=[json.loads(line) for line in ledger[prefix['bytes']:].splitlines()]
 encoding_check,actual_suffix=validate_suffix(original_prefix,proposal_pin,encoded_events,R)
 need(actual_suffix==ledger[prefix['bytes']:],'Actual installed compact suffix differs')
 encoding_receipt=read(D+'ledger-encoding-validation-v1.json')
 need(con['ledger_encoding_validation']==pin(D+'ledger-encoding-validation-v1.json'),'Continuity pins another encoding validation')
 need(all(encoding_receipt.get(k)==v for k,v in encoding_check.items()) and encoding_receipt.get('root_admission')==encoding_admission and encoding_receipt.get('all_full_events_exactly_reconstructed') is True,'Actual encoding validation differs from installed bytes')
 need([expand_event(e,R) for e in encoded_events]==read(proposal_pin['path'])['events'],'Installed events do not expand to full proposal')
 frontier=read_pinned(R,capture['previous_frontier_manifest']);need(frontier['successor']==capture['complete_predecessor_scope'],'Published predecessor frontier differs')
 need(subprocess.run(['git','merge-base','--is-ancestor',b['repository_commit'],'HEAD'],cwd=R).returncode==0,'Baseline not ancestor')
 sizes=put(D+'final-artifact-size-check-v1.json',artifact_sizes(b['repository_commit']))
 paths=dict(ledger_encoding_validation=D+'ledger-encoding-validation-v1.json',ledger_encoding_admission=D+'ledger-encoding-admission-v1.json',lossless_ledger_encoder='campaign-code/theory419/publication-engineering/compact_ledger_events_v1.py',publication_support='campaign-code/theory419/root/publication-support-v1.json',opening_scope=capture['execution_scope']['path'],independent_review_count_bridge='campaign-code/theory419/publication-engineering/review_count_view_v2.py',independent_review_schema_review='campaign-code/theory419/review-continuity-independent/closure-schema-review-v1.json',publication_evidence_adoption=ADOPTION,publication_evidence_helper='campaign-code/theory419/publication-prep/publication_evidence_v2.py',baseline=BASELINE,root_input_versions=D+'input-versions-v1.json',root_mathematics=role('reviewed_mathematics'),root_adjudication=current_inputs['mathematical_adjudication'],coordinate_specification=current_inputs['coordinate_specification'],publication_contract=D+'publication-contract-v1.json',full_coverage=D+'complete-receiver-coverage-v1.json.gz',qualified_coverage=count_qualification['qualified_coverage']['path'],count_semantics_qualification=D+'count-semantics-qualification-v1.json',context_count_helper='campaign-code/theory419/publication-engineering/derive_context_counts_v1.py',native_review=evidence_adoption['roles']['native']['path'],service_runtime_review=evidence_adoption['roles']['runtime']['path'],local_debt=role('local_debt_lifecycle'),residual_handoff=role('residual_handoff'),protected_effort=effort_path(),publication='theory419-scoped-math-publication-v1.json',search='theory419-search-current-v1.json',manual='theory419-search-manual-v1.md',checked_services='atlas-deltas/theory419/checked-source-services-v1.json',source_context='theory419-source-context-manifest-v1.json',works='theory419-work-evidence-manifest-v1.json',halo='halo-deltas/theory419/manifest.json',trajectory='campaign-code/theory419/trajectory/manifest-v1.json',trajectory_evaluation=evidence_adoption['roles']['evaluation']['path'],successor=SUCCESSOR,successor_test_portfolio=role('successor_portfolio'),campaign_goal=b['goal']['path'],local_completion=D+'local-binding-completion-v1.json',local_completion_review=review_path,public_validation=PUBLIC,official_closure=D+'official-closure-check-v1.json',official_successor=D+'official-successor-check-v1.json',closure_implementation=str(Path(__file__).resolve().relative_to(R)),closure_receipt_helper='campaign-code/theory419/publication-engineering/closure_receipt_views_v1.py',exact_binding_closure_helper='campaign-code/theory419/publication-engineering/whole_binding_closure_v1.py')
 out=dict(schema='Theory419CampaignValidation-v1',status='PASS-WITH-EXPLICIT-GUARDS',automatic_promotions=0,baseline_commit=b['repository_commit'],ledger_events=con['closing_events'],current_library=pub['cumulative_reviewed_records'],current_scoped=pub['cumulative_scoped'],current_pending=pub['cumulative_pending'],source_actions=b['counts']['source_actions'],successor_tests=len(tests),successor_contexts=b['counts']['contexts'],successor_active_contexts=con['successor_active_contexts'],opening_binding_investigations=b['counts']['bindings'],context_semantics_counts=context_semantics,independent_review_count_projection=review_count_projection,paper_execution_fraction=str(frac),all_individual_artifacts_under100MB=True,final_size_check=sizes,coverage_authority='Receiver-specific prospective investigations and literal residuals; not independent proofs or broad closures.',goal_complete=False,enclosing_goal_still_active=True,requested_campaign_count=opening_scope['requested_campaign_count'],successor_campaign=NEXT)
 for part in (partition,counts,pc,tc,{k:pin(p)for k,p in paths.items()}):
  need(not(out.keys()&part.keys()),'Duplicate closure report keys');out.update(part)
 print(json.dumps(dict(status=out['status'],validation=put(VALIDATION,out),applied=APPLY)))

def prepare_closure():
 v=verified_validation();capture=load_capture();commits=git('rev-list','--reverse',load_baseline()['repository_commit']+'..HEAD').splitlines();need(commits,'At least one committed campaign phase required')
 closure=put('theory419-closure-v1.json',dict(schema='Theory419CampaignClosureGate-v1',status='Validated campaign scope; enclosing synthesis commit, actual clean observation and documentary push still required.',adjudicated_by='root',validation=pin(VALIDATION),full_successor=pin(SUCCESSOR),successor_instructions=pin('next-campaign-after-theory419-v1.md'),synthesis=pin('theory419-synthesis-v1.md'),semantic_phase_commits=commits,all_broad_original_parents_pending=True,complete_by_enclosing_synthesis_commit=True,actual_commit_and_clean_check_pending=True,automatic_promotions=0,goal_complete=False,enclosing_goal_still_active=True))
 op=capture['previous_frontier_manifest']['path'];cp='discovery-frontier/manifest-v'+str(capture['next_manifest_version'])+'.json';manifest=read(op)
 manifest.update(schema='ResearchFrontierManifest-v'+str(capture['next_manifest_version']),parent_manifest=pin(op),status='Validated Theory419 closure; actual clean documentary push pending; goal remains active.',event_count=v['ledger_events'],event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),executed_scope=pin('campaign-code/theory419/executed-scope-v1.json'),successor=pin(SUCCESSOR),new_completed_scoped_clauses=v['scoped_records'],closure=closure,complete_campaign_claimed=False,closure_validation=pin(VALIDATION),goal_complete=False)
 mp=put(cp,manifest);pointer=read('research-frontier-current.json')
 refs={'root_input_versions':D+'input-versions-v1.json','active_execution_scope':'campaign-code/theory419/executed-scope-v1.json','active_publication':'theory419-scoped-math-publication-v1.json','checked_source_services':'atlas-deltas/theory419/checked-source-services-v1.json','commitment_scope':SUCCESSOR,'complete_new_discovery_frontier':'theory419-discovery-backlog-v1.json','current_blind_adjudication':'campaign-code/theory419/root/blind-publication-adjudication-v1.json','current_local_debt_lifecycle':input_path('local_debt_lifecycle'),'current_manual':'theory419-search-manual-v1.md','current_receiver_coverage':read(D+'count-semantics-qualification-v1.json')['qualified_coverage']['path'],'current_count_semantics_qualification':D+'count-semantics-qualification-v1.json','current_residual_handoff':input_path('residual_handoff'),'current_trajectory':'campaign-code/theory419/trajectory/manifest-v1.json','final_root_adjudication':'theory419-commitment-adjudication-v1.json','operational_search':'theory419-search-current-v1.json','protected_effort':effort_path(),'scope':'next-campaign-after-theory419-v1.md','current_synthesis':'theory419-synthesis-v1.md','current_validation':VALIDATION,'current_manual_validation':PUBLIC}
 refs.update(current_qualified_record_manifest=read('theory419-search-current-v1.json')['reviewed_frontier']['current_receiver_qualifications']['path'])
 for key in ['current_scope_qualification','current_search_deployment_repair','current_qualification_extension']:
  if key in pointer:pointer['inherited_theory418_'+key]=pointer.pop(key)
 pointer.update({k:pin(p)for k,p in refs.items()});pointer.update(last_published_campaign=C,frontier_manifest=mp,campaign_closure=closure,campaign_goal=load_baseline()['goal'],requested_campaign_count=read_pinned(R,load_baseline()['execution_scope'])['requested_campaign_count'],active_campaign_status='validated-awaiting-clean-closure',status='Theory419 validated; complete Theory420 scope conserved. Clean synthesis observation and documentary push remain.',next_campaign_opened=False,campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True,validate='python3 apoly/research_commitments.py validate --scope '+SUCCESSOR)
 put('research-frontier-current.json',pointer,mutable=True);print(json.dumps(dict(status='CLOSURE-READY',closure=closure,goal_complete=False)))
def observe_clean():
 status=git('status','--porcelain');need(not status,'Working tree is not clean');verified_validation();head=git('rev-parse','HEAD');path='campaign-code/theory419/actual-clean-closure-v1.json';need(not(R/path).exists(),'Actual clean receipt already exists; inspect rather than rewrite')
 receipt=put(path,dict(schema='ActualCleanCampaignClosure-v1',campaign=C,clean_tree=True,status_porcelain=status,synthesis_commit=head,observed_utc=datetime.now(timezone.utc).isoformat(),validation=pin(VALIDATION),closure=pin('theory419-closure-v1.json'),complete_successor=pin(SUCCESSOR),next_campaign_unopened=True,automatic_promotions=0,goal_complete=False,enclosing_goal_still_active=True,documentary_commit_and_regular_push_still_required=True))
 pointer=read('research-frontier-current.json');pointer.update(active_campaign_status='actual-clean-closed',status='Actual clean Theory419 synthesis observed; documentary commit, ordinary push and actual remote equality still required. Theory420 unopened.',actual_clean_closure=receipt,actual_Theory419_clean_closure=receipt,next_campaign_opened=False,campaign_scope_achieved=True,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True);put('research-frontier-current.json',pointer,mutable=True)
 print(json.dumps(dict(status='ACTUAL-CLEAN-CLOSURE-OBSERVED',receipt=receipt,synthesis_commit=head,goal_complete=False)))
def merge_final_report(s,result,**metadata):
 """Merge equal shared predicates; reject any conflicting report field."""
 need(all(s[k]==result[k] for k in s.keys()&result.keys()),'Conflicting final-state fields')
 merged={**s,**result}
 need(not(merged.keys()&metadata.keys()),'Metadata shadows final-state field')
 return {**metadata,**merged}
def verify_final():
 need(not git('status','--porcelain'),'Working tree is not clean');v=verified_validation();path='campaign-code/theory419/actual-clean-closure-v1.json';a=read(path)
 need(a['campaign']==C and a['clean_tree']is True and a['validation']==pin(VALIDATION)and a['closure']==pin('theory419-closure-v1.json')and a['complete_successor']==pin(SUCCESSOR),'Actual clean receipt differs')
 need(read(D+'official-closure-check-v1.json')['status']==read(D+'official-successor-check-v1.json')['status']=='PASS'and v['successor']==pin(SUCCESSOR),'Official successor/closure differs')
 head=git('rev-parse','HEAD');upstream=git('rev-parse','@{upstream}');branch=git('symbolic-ref','--quiet','--short','HEAD');remote=git('config','--get','branch.'+branch+'.remote');merge=git('config','--get','branch.'+branch+'.merge')
 need(remote and remote!='.'and merge.startswith('refs/heads/'),'Real tracked remote required');ls=git('ls-remote','--exit-code',remote,merge).splitlines();need(len(ls)==1,'Ambiguous remote branch');remote_head,remote_ref=ls[0].split();need(remote_ref==merge,'Remote ref differs')
 committed=subprocess.check_output(['git','show','HEAD:'+path],cwd=R)==(R/path).read_bytes()
 ancestor=lambda c:subprocess.run(['git','merge-base','--is-ancestor',c,head],cwd=R).returncode==0
 s=dict(campaign=C,successor_campaign=NEXT,clean_tree=not git('status','--porcelain'),actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=committed,baseline_is_ancestor=ancestor(load_baseline()['repository_commit']),synthesis_is_ancestor=ancestor(a['synthesis_commit']),head=head,upstream_head=upstream,remote_head=remote_head,automatic_promotions=0)
 result=final_state_assertions(s);artifact_sizes(load_baseline()['repository_commit'],clean=True)
 print(json.dumps(merge_final_report(s,result,schema='Theory419ActualFinalReadiness-v2',status='PASS',final_check_implementation=pin(str(Path(__file__).resolve().relative_to(R))),actual_clean_receipt=pin(path),validation=pin(VALIDATION),complete_successor=pin(SUCCESSOR),campaign_goal=load_baseline()['goal'],remote=remote,remote_branch=merge,observed_utc=datetime.now(timezone.utc).isoformat(),tool_goal_mutations=0,repository_writes=0),sort_keys=True,indent=2))

def missing():
 from input_versions_v1 import MAP,conventional_paths
 local_review=LOCAL_REVIEW
 if(R/(D+'publication-contract-v1.json')).exists():
  decision_ref=read(D+'publication-contract-v1.json')['root_publication_decisions']
  if(R/decision_ref['path']).exists():
   declared=read(decision_ref['path']).get('local_binding_independent_review')
   if type(declared)is dict and type(declared.get('path'))is str:local_review=declared['path']
 paths=['campaign-code/theory419/root/publication-support-v1.json',D+'ledger-encoding-admission-v1.json',D+'ledger-encoding-validation-v1.json',BASELINE,MAP,D+'publication-contract-v1.json',D+'continuity-conservation-v1.json',D+'official-closure-check-v1.json',D+'official-successor-check-v1.json',D+'local-binding-completion-v1.json',local_review,PUBLIC,D+'count-semantics-qualification-v1.json',D+'complete-receiver-coverage-v1.json.gz',ADOPTION,SUCCESSOR,'theory419-scoped-math-publication-v1.json','theory419-search-current-v1.json','theory419-search-manual-v1.md']
 if(R/ADOPTION).exists():paths += [r['path']for r in read(ADOPTION)['roles'].values()]
 if(R/MAP).exists():paths += [r['path']for r in read(MAP)['inputs'].values()]
 else:paths += list(conventional_paths().values())
 return dict(schema='Theory419ClosureMissingInputs-v1',status='GUIDANCE-NOT-VALIDATION',missing=[p for p in paths if not(R/p).exists()],required_public_schema='public_review_counts and postactivation native checks in the actual closure implementation',automatic_promotions=0,repository_writes=0)

if __name__=='__main__':
 p=argparse.ArgumentParser(description='Read-only by default; --apply permits root documentary serialization only. Never commits, pushes, changes goals or opens Theory420.')
 p.add_argument('stage',choices=['missing','validate','prepare-closure','observe-clean','verify-final']);p.add_argument('--apply',action='store_true');a=p.parse_args()
 need(not a.apply or a.stage in {'validate','prepare-closure','observe-clean'},'--apply not supported for read-only stage')
 APPLY=a.apply
 try:
  if a.stage=='missing':print(json.dumps(missing(),indent=2))
  else:{'validate':validate,'prepare-closure':prepare_closure,'observe-clean':observe_clean,'verify-final':verify_final}[a.stage]()
  if PLANNED:print(json.dumps(dict(status='PREVIEW-ONLY',planned_outputs=[pin(p)for p in PLANNED],repository_writes=0),indent=2))
 except (ValueError,KeyError,FileNotFoundError) as e:
  print(json.dumps(dict(status='BLOCKED',reason=str(e),goal_complete=False,automatic_promotions=0)),file=sys.stderr);sys.exit(2)
