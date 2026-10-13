"""Build controlled additive candidates; writes only this directory."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
D='campaign-code/theory397/'
outputs=[]

def pin(path):
    data=path.read_bytes();return dict(path=str(path.relative_to(R)),bytes=len(data),sha256=sha256(data).hexdigest())

def change(text, old, new):
    assert text.count(old)==1,(old[:140],text.count(old))
    return text.replace(old,new)

def save(src, target, text):
    path=HERE/Path(target).name
    path.write_text(text)
    outputs.append(dict(source=pin(R/src),candidate=pin(path),destination=D+target))

src=D+'publication-engineering/assemble_authorized_inputs_v1.py'
s=(R/src).read_text()
s=change(s,'import argparse,copy,gzip,json,os,re,tempfile','import argparse,copy,gzip,json,os,re,tempfile,sys\nsys.path.insert(0,str(Path(__file__).resolve().parents[3]/"campaign-code/theory397/closure-extension"))\nfrom whole_binding_closure_v1 import validate_admission, validate_lifecycle, validate_residuals, pairs')
s=change(s," def check(self,ref):\n  need(type(ref)is dict", """ def check(self,ref):
  if type(ref)is dict and type(ref.get('path'))is str and ref['path'].startswith('../poly-assist/sources/'):
   suffix=ref['path'][len('../poly-assist/'):]
   need('..'not in Path(suffix).parts and str(Path(suffix))==suffix,'Unsafe corpus evidence path')
   mirror=self.root.parent/'poly-assist';target=mirror/suffix
   need(target.resolve()==target and target.resolve().is_relative_to(mirror) and not target.is_symlink(),'Escaped/symlinked corpus evidence')
   raw=target.read_bytes();need(type(ref.get('bytes'))is int and dict(path=ref['path'],bytes=len(raw),sha256=sha256(raw).hexdigest())=={k:ref[k]for k in ('path','bytes','sha256')},'Changed read-only corpus evidence pin')
   return
  need(type(ref)is dict""")
s=change(s," def math_ref(self):",''' @cached_property
 def binding_admission(self):
  d=self.read(self.decisions_path);scope=self.read(D+'execution-scope-v1.json')
  return validate_admission(d,self.pin(self.selected_path),scope['operative_binding_view'],self.read,self.check)
 def math_ref(self):''')
s=change(s,"('Theory397ContinuityFinalAdvisory-v1','Theory397ContinuityFinalAdvisory-v2')","('Theory397ContinuityFinalAdvisory-v1','Theory397ContinuityFinalAdvisory-v2','Theory397ContinuityFinalAdvisory-v3')")
s=change(s,"data['new_whole_binding_closures']==0","data['new_whole_binding_closures']==self.read(self.decisions_path)['new_whole_binding_closures']")
s=change(s," for key in ('new_native_rules','new_native_interfaces','new_whole_binding_closures','new_exact_local_discharges'):"," for key in ('new_native_rules','new_native_interfaces'):")
s=change(s," return j\n\ndef selection", " p.binding_admission\n return j\n\ndef selection")
s=change(s,"new_whole_binding_closures=0,selected=p.pin(p.selected_path)","new_whole_binding_closures=d['new_whole_binding_closures'],binding_completion_admission=d.get('binding_completion_admission'),selected=p.pin(p.selected_path)")
s=change(s,"new_exact_local_discharges=0,current_historical_pending_records=","new_exact_local_discharges=d['new_exact_local_discharges'],new_whole_binding_closures=d['new_whole_binding_closures'],binding_completion_admission=d.get('binding_completion_admission'),root_publication_decisions=p.pin(p.decisions_path),current_historical_pending_records=")
s=change(s,"v['whole_binding_closures']==0","v['whole_binding_closures']==d['new_whole_binding_closures']")
s=change(s," cov.update(root_adjudicated=True", " admission=p.binding_admission;closed=pairs(admission['completed_bindings'],'Admitted closures')if admission else set()\n opening_view=p.read(p.read(D+'execution-scope-v1.json')['operative_binding_view']['path']);opening_pairs=pairs(opening_view['operative_pairs'],'Opening operative',False)\n need(len(opening_pairs)==p.capture['counts']['bindings'],'Opening capture count differs')\n cov.update(root_adjudicated=True")
s=change(s,"authority='Bounded receiver-local producer investigations under the root continuity note; scoped inputs do not close whole original predicates.'","authority='All opening receiver investigations retained. Only explicit independently reviewed exact literal completions may leave the successor pending partition; broad parents remain open.'")
s=change(s,"r['facet_closed']is False","r['facet_closed']is ((r['commitment_id'],r['facet_id'])in closed)")
s=change(s,"root_attempt_authority='Root accepts this bounded producer investigation and explicit missing interface under the pinned continuity note. Literal original predicates remain pending.'","root_attempt_authority=('Root accepts the explicit independently reviewed completion of this exact literal local predicate; broader parent remains pending.'if(r['commitment_id'],r['facet_id'])in closed else'Root accepts this bounded producer investigation and explicit missing interface under the pinned continuity note. Literal original predicate remains pending.')")
s=change(s," p.write(H+'root-residual-decisions-v1.json',res)"," remaining=validate_residuals(res,opening_pairs,closed)\n p.write(H+'root-residual-decisions-v1.json',res)")
s=change(s," old=p.prior('local_debt_lifecycle');need(life['completed_bindings']==old['completed_bindings'] and len(life['completed_bindings'])==p.capture['counts']['completed_inputs'],'Historical completed inputs changed');p.write(H+'local-debt-lifecycle-v1.json',life)"," old=p.prior('local_debt_lifecycle');need(len(old['completed_bindings'])==p.capture['counts']['completed_inputs'],'Historical completed inputs changed')\n validate_lifecycle(old['completed_bindings'],life['completed_bindings'],admission)\n p.write(H+'local-debt-lifecycle-v1.json',life)")
line=next(line for line in s.splitlines()if "p.write(H+'local-binding-completion-v1.json'"in line)
new=""" completed=[]if admission is None else admission['completed_bindings']
 p.write(H+'local-binding-completion-v1.json',dict(schema='Theory397RootLocalBindingCompletion-v2',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,broad_parents_pending=p.capture['counts']['parents'],completed_bindings=completed,evidence=[p.pin(H+'complete-receiver-coverage-v1.json'),p.math_ref(),authority_note],full_parent_closed=False,historical_contexts_preserved=p.capture['counts']['contexts'],independent_binding_experiments=0,new_completed_inputs=len(life['completed_bindings']),new_whole_binding_closures=len(closed),old_completed_inputs=p.capture['counts']['completed_inputs'],prospective_binding_investigations=len(opening_pairs),reason=d['local_binding_completion_reason'],record_ids=sorted({rid for r in completed for rid in r['record_ids']}),remaining_broader_questions_retained=True,successor_operative_bindings=len(remaining),successor_operative_facets=len({f for c,f in remaining}),binding_completion_admission=d.get('binding_completion_admission'),independent_review=None if admission is None else admission['independent_review'],root_publication_decisions=p.pin(p.decisions_path)))
 p.write(H+'local-discharge-relations-v1.json',dict(schema='Theory397ExactLocalDischargeRelations-v1',root_adjudicated=True,automatic_promotions=0,binding_completion_admission=d.get('binding_completion_admission'),rows=[dict(source=r['record_ids'][0],target=r['facet_id'],commitment_id=r['commitment_id'],evidence=r['proof_evidence'],literal_reference=r['literal_reference'],full_parent_closed=False,automatic_promotions=0)for r in completed]))"""
s=change(s,line,new)
s=s.replace('Theory397AuthorizedInputPlan-v1','Theory397AuthorizedInputPlan-v2')
save(src,'publication-engineering/assemble_authorized_inputs_v2.py',s)

src=D+'publication-prep/preflight_v4.py';s=(R/src).read_text()
s=change(s,'import json','import json,gzip\nimport sys\nsys.path.insert(0,str(Path(__file__).resolve().parents[3]/"campaign-code/theory397/closure-extension"))\nfrom whole_binding_closure_v1 import validate_admission, validate_lifecycle, pairs')
s=change(s,"def validate(stage='publish'):","def read_document(path):\n    raw=raw_bytes(path)\n    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)\n\ndef validate(stage='publish'):")
s=change(s,"    del scope,questions",'''    decisions_ref=contract['root_publication_decisions'];check_refs(decisions_ref,seen)
    decisions=read(decisions_ref['path'])
    admission=validate_admission(decisions,pin(input_path('selected_records')),scope['operative_binding_view'],read_document,lambda ref:check_refs(ref,seen))
    require(contract.get('binding_completion_admission')==decisions.get('binding_completion_admission'), 'Contract completion admission differs')
    require(contract['new_exact_local_discharges']==decisions['new_exact_local_discharges'] and contract['new_whole_binding_closures']==decisions['new_whole_binding_closures'], 'Contract completion counts differ')
    lifecycle=read(input_path('local_debt_lifecycle'));validate_lifecycle(previous_lifecycle['completed_bindings'],lifecycle['completed_bindings'],admission)
    discharge=read(D+'root/local-discharge-relations-v1.json');check_refs(discharge,seen)
    expected=[]if admission is None else [dict(source=r['record_ids'][0],target=r['facet_id'],commitment_id=r['commitment_id'],evidence=r['proof_evidence'],literal_reference=r['literal_reference'],full_parent_closed=False,automatic_promotions=0)for r in admission['completed_bindings']]
    require(discharge['root_adjudicated'] is True and discharge['automatic_promotions']==0 and discharge['rows']==expected and discharge['binding_completion_admission']==decisions.get('binding_completion_admission'), 'Unauthorized atlas local discharge relation')
    del scope,questions''')
save(src,'publication-prep/preflight_v5.py',s)

src=D+'publication-prep/finalize_continuity_v6.py';s=(R/src).read_text()
s=change(s,'import json','import json\nimport sys\nsys.path.insert(0,str(Path(__file__).resolve().parents[3]/"campaign-code/theory397/closure-extension"))\nfrom whole_binding_closure_v1 import validate_admission,validate_lifecycle')
s=change(s,'from preflight_v4 import','from preflight_v5 import')
s=change(s,"assert previous_completed==completed, 'New whole-binding completion requires a separately reviewed closure extension'",'''contract=read('campaign-code/theory397/root/publication-contract-v1.json')
from preflight_v5 import check_refs,read_document
check_refs(contract['root_publication_decisions'])
decisions=read(contract['root_publication_decisions']['path'])
admission=validate_admission(decisions,pin(input_path('selected_records')),scope['operative_binding_view'],read_document,check_refs)
validate_lifecycle(read(predecessor_input_path('local_debt_lifecycle'))['completed_bindings'],read(input_path('local_debt_lifecycle'))['completed_bindings'],admission)
assert completed-previous_completed==set()if admission is None else completed-previous_completed=={(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']}''')
s=change(s,"contexts=sum(len(q['current_facet_receiver_interpretations']) for q in successor_questions)","contexts=sum(len(q['current_facet_receiver_interpretations']) for q in successor_questions)\nactive_contexts=sum(1 for q in successor_questions for f in q['current_facet_receiver_interpretations']if(q['commitment_id'],f['facet_id'])in operative)")
s=change(s,"completed_local_bindings=len(completed),full_context_occurrences=contexts","completed_local_bindings=len(completed),full_context_occurrences=contexts,active_context_occurrences=active_contexts,new_whole_binding_closures=len(completed-previous_completed)")
s=change(s,"successor_contexts=contexts,completed_local_bindings=len(completed)","successor_contexts=contexts,successor_active_contexts=active_contexts,new_whole_binding_closures=len(completed-previous_completed),completed_local_bindings=len(completed)")
save(src,'publication-prep/finalize_continuity_v7.py',s)
for old,new in [('publish_scoped_math_v9.py','publish_scoped_math_v10.py'),('assemble_records_v11.py','assemble_records_v12.py')]:
 src=D+'publication-prep/'+old;s=(R/src).read_text();s=change(s,'from preflight_v4 import','from preflight_v5 import')
 if old=='publish_scoped_math_v9.py':s=change(s,"read('campaign-code/theory397/root/local-discharge-relations-v1.json')['rows'] if (ROOT/'campaign-code/theory397/root/local-discharge-relations-v1.json').exists() else []","read('campaign-code/theory397/root/local-discharge-relations-v1.json')['rows']")
 save(src,'publication-prep/'+new,s)
src=D+'publication-prep/run_publication_v14.py';s=(R/src).read_text();s=change(s,'from preflight_v4 import','from preflight_v5 import')
for old,new in [('publish_scoped_math_v9.py','publish_scoped_math_v10.py'),('assemble_records_v11.py','assemble_records_v12.py'),('finalize_continuity_v6.py','finalize_continuity_v7.py')]:s=change(s,old,new)
save(src,'publication-prep/run_publication_v15.py',s)

src=D+'publication-engineering/finish_campaign_v6.py';s=(R/src).read_text()
s=change(s,'import argparse,json,os,re,subprocess,sys,tempfile','import argparse,json,os,re,subprocess,sys,tempfile,gzip')
s=change(s,"def read(p):return json.loads((R/p).read_bytes())","def read(p):\n raw=(R/p).read_bytes();return json.loads(gzip.decompress(raw)if p.endswith('.gz')else raw)")
s=change(s,'from closure_receipt_views_v1 import current_trajectory_check,changed_paths', '''sys.path.insert(0,str(R/'campaign-code/theory397/publication-engineering'))
sys.path.insert(0,str(R/'campaign-code/theory397/closure-extension'))
from closure_receipt_views_v1 import current_trajectory_check,changed_paths
from whole_binding_closure_v1 import exact_partition,validate_admission,validate_lifecycle''')
a=s.index('def exact_partition(');b=s.index('def final_state_assertions(',a);s=s[:a]+s[b:]
s=change(s,"review=read(LOCAL_REVIEW)","review_path=LOCAL_REVIEW if not local.get('independent_review')else local['independent_review']['path'];review=read(review_path)")
s=change(s," for k in ('parents','facets','bindings','completed_inputs'):need(partition[k]==b['counts'][k],'Baseline partition differs: '+k)",''' decisions_ref=contract['root_publication_decisions'];checked_pin_tree(decisions_ref);decisions=read(decisions_ref['path'])
 admission=validate_admission(decisions,pin(role('selected_records')),opening_scope['operative_binding_view'],read,checked_pin_tree)
 need(local.get('binding_completion_admission')==decisions.get('binding_completion_admission'),'Local decision does not pin current root admission')
 validate_lifecycle(read_pinned(R,opening_scope['local_debt_lifecycle'])['completed_bindings'],lifecycle['completed_bindings'],admission)
 need(partition['parents']==b['counts']['parents'],'Parent set count changed')
 need(partition['bindings']+partition['new_whole_binding_closures']==b['counts']['bindings'],'Opening/successor binding partition differs')
 need(partition['completed_inputs']==b['counts']['completed_inputs']+partition['new_whole_binding_closures'],'Completed input append count differs')
 need(con['inherited_facets']==b['counts']['facets'] and con['inherited_bindings']==b['counts']['bindings'],'Opening counts changed')''')
s=change(s,"len(coverage['rows'])==partition['bindings']","len(coverage['rows'])==b['counts']['bindings']")
s=change(s,"local_completion_review=LOCAL_REVIEW","local_completion_review=review_path")
s=change(s," x=read(VALIDATION);need(x['status']=='PASS-WITH-EXPLICIT-GUARDS'and x['goal_complete']is False,'Invalid campaign validation');checked_pin_tree(x);return x", """ x=read(VALIDATION);need(x['status']=='PASS-WITH-EXPLICIT-GUARDS'and x['goal_complete']is False,'Invalid campaign validation');checked_pin_tree(x)
 contract=read(x['publication_contract']['path']);decisions=read(contract['root_publication_decisions']['path'])
 checked_pin_tree(contract['root_publication_decisions'])
 roles=read(x['root_input_versions']['path'])['inputs'];baseline=read(x['baseline']['path']);opening=read(baseline['execution_scope']['path'])
 validate_admission(decisions,roles['selected_records'],opening['operative_binding_view'],read,checked_pin_tree)
 return x""")

s=change(s," need(con['inherited_contexts']==con['successor_contexts']==b['counts']['contexts'],'Context conservation differs')"," need(con['inherited_contexts']==con['successor_contexts']==b['counts']['contexts'],'Context conservation differs')\n successor_pairs=unique_pairs(read_pinned(R,con['operative_view'])['operative_pairs'],'Successor active pairs')\n active_contexts=sum(1 for q in opening_questions for f in q['current_facet_receiver_interpretations']if(q['commitment_id'],f['facet_id'])in successor_pairs)\n need(con['successor_active_contexts']==active_contexts,'Active context count differs from exact retained partition')")
s=change(s,"closure_implementation=str(Path(__file__).resolve().relative_to(R))","closure_implementation=str(Path(__file__).resolve().relative_to(R)),closure_receipt_helper='campaign-code/theory397/publication-engineering/closure_receipt_views_v1.py',exact_binding_closure_helper='campaign-code/theory397/closure-extension/whole_binding_closure_v1.py'")
s=change(s,"successor_contexts=b['counts']['contexts'],paper_execution_fraction=","successor_contexts=b['counts']['contexts'],successor_active_contexts=con['successor_active_contexts'],opening_binding_investigations=b['counts']['bindings'],paper_execution_fraction=")
s=s.replace('closure requires zero new whole-binding','closure requires explicitly reviewed exact whole-binding')
save(src,'publication-engineering/finish_campaign_v7.py',s)
manifest=dict(schema='Theory397ExactClosureEngineeringCandidate-v1',automatic_promotions=0,authoritative_writes_performed=False,installation_requires_root=True,mathematical_admission_inferred=False,outputs=outputs,helper=pin(HERE/'whole_binding_closure_v1.py'),preserved_originals=[r['source']for r in outputs])
(HERE/'candidate-plan-v1.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(dict(status='CANDIDATES-ONLY',files=len(outputs),automatic_promotions=0)))
