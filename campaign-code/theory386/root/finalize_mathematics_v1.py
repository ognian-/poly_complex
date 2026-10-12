"""Apply explicit root decisions, preserving all evidence and exact completed local tests."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'root/'
sys.path.insert(0,str(R/D/'publication-prep'))
from campaign_context_v1 import predecessor_input_path

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def ref(p,ptr=''):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def freeze(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();assert len(b)<100000000,(p,len(b));f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def ls(x):return x if isinstance(x,list)else[x]
decision=read(O+'scoped-math-admission-v1.json');assert decision['root_adjudicated']and decision['automatic_promotions']==0
reviews={k:[D+'review-'+v+'/review-v1.json',D+'review-'+v+'/'+p]for k,v,p in [('geometry','geometry','review.md'),('analytic','analytic','fullreview-v1.md'),('integral-history','integral','reconstruction-v1.md'),('root','prismatic','fullmathreview.md')]}
for k in ['geometry','integral','analytic','prismatic']:assert (R/D/('review-'+k)/('review-seal-v1.json'if k=='integral'else'seal-v1.json')).is_file()
math=pin(O+'mathematical-adjudication-v1.md');rs=copy.deepcopy(read(O+'selected-records-draft-v1.json')['records']);assert len(rs)==48
for r in rs:
 q=decision['record_decisions'][r['id']];assert q['decision']=='admit-scoped-with-guards'
 r['historical_candidate_targets']=dict(parents=r['parents'],watched_facets=r['watched_facets'])
 r['parents']=q.get('parents',r['parents']);r['watched_facets']=q.get('watched_facets',r['watched_facets'])
 r['historical_candidate_guards']=copy.deepcopy(r['guards']);r['historical_candidate_statement']=r['statement'];r['historical_candidate_remaining_operand']=r['remaining_operand']
 r.update(statement=q['statement'],remaining_operand=q['remaining_operand'],authority=q['authority'],authority_class=q['authority'],root_adjudicated=True,root_adjudication_required=False,adjudicated_by='root',status='accepted-scoped-with-guards',callable_services=q['callable_services'],root_mathematical_adjudication=math,guard_supersession=q['guard_supersession'],guards=copy.deepcopy(q['reviewed_current_guards'])+q['qualifications'],authority_boundary='Only this receiver-local clause is admitted. Exact local completion is separately recorded; no broad parent completion, native input, source-law provenance or automatic composition follows.')
 r['evidence'] += [pin(p)for p in reviews[r['integration_lane']]]+q['supplemental_evidence']
 r['source_action_results']=q['source_action_results'];r.pop('proposed_callable_services',None);r.setdefault('title',r['id'][5:].replace('-',' '))
 if r['id']=='t386-CM11-integral-signed-curve-polarization-retraction':r['formal_kernel_scope']=dict(source=pin('env-lean/EnvLean/Theory386RetainedRetractions.lean'),receipt=pin(O+'retraction-transport/formal-receipt-v1.json'),theorems='Five abstract ring implications from P^2=P,Q^2=Q,PQ=Q,QP=P',geometric_hypotheses_formalized=False)
selected=freeze(O+'selected-records-input-v1.json',dict(root_adjudicated=True,records=rs,automatic_promotions=0))
freeze(O+'reviewed-mathematics-freeze-v1.json',dict(root_adjudicated=True,selected=selected,root_decision=pin(O+'scoped-math-admission-v1.json'),reviews=[pin(p)for rr in reviews.values()for p in rr],lane_advisories=[pin(D+p)for p in ['geometry/seal-v1.json','integral-history/primary-seal-v1.json','analytic/complete-seal-v1.json','root/prismatic/seal-v1.json']],selective_formalization='Five new abstract retained-retraction ring implications are Lean checked; geometric hypotheses are written and independently reviewed.',formal_receipt=pin(O+'retraction-transport/formal-receipt-v1.json'),runtime_validation=pin(D+'review-runtime/review-v1.json'),automatic_promotions=0))
cv=read(D+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz');rows=cv['rows']
gp=D+'review-geometry/coverage-family-review-v1.json';gd=read(gp);gf={q['facet_id']:(i,q)for i,q in enumerate(gd['facet_reviews'])}
go={q['facet_id']:q for q in read(D+'review-geometry/root-coverage-overrides-v1.json')['rows']}
ap=D+'review-analytic/coverage-family-qualifications-v1.json';aq={q['family_id']:(i,q)for i,q in enumerate(read(ap)['families'])}
axp=D+'review-analytic/binding-source-qualifications-v1.json';ax={(q['commitment_id'],q['facet_id']):(i,q)for i,q in enumerate(read(axp)['qualifications'])}
ip=decision['integral_coverage_review']['path'];iq={(q['commitment_id'],q['facet_id']):(i,q)for i,q in enumerate(read(ip)['binding_qualifications'])}
pp=O+'postchange-peer-applications-v1.json';peer={q['facet_id']:(i,q)for i,q in enumerate(read(pp)['rows'])}
cl=read(O+'local-normalization-completion-v1.json');closed={(q['commitment_id'],q['facet_id'])for q in cl['completed_bindings']};assert len(closed)==8
for r in rows:
 pair=r['commitment_id'],r['facet_id'];lane=r['lane'];r['primary_advisory_application']=r.pop('actual_receiver_application');r['primary_advisory_remaining_operand']=copy.deepcopy(r['current_residual'])
 r.update(root_adjudicated=True,adjudicated_by='root',status='substantive-bounded-receiver-pass-with-retained-residual',independent_experiment_per_binding=False)
 r['review_qualifications'].append(ref(reviews[lane][0]))
 if lane=='geometry':
  i,q=gf[r['facet_id']];r['review_qualifications'].append(ref(gp,'/facet_reviews/'+str(i)))
  r['review_qualifications'] += [ref(gp,'/families/'+str(j))for j in q['family_indices']]
  r['authoritative_application_qualification']=[q['qualification']];r['reviewed_receiver_application']=q['qualification'];r['current_residual']=q['current_reviewed_residual'];r['new_precise_family_residuals']=q['new_precise_residuals']
  if r['facet_id']in go:r['current_residual']=go[r['facet_id']]['current_reviewed_residual'];r['review_qualifications'].append(ref(D+'review-geometry/root-coverage-overrides-v1.json'))
 elif lane=='analytic':
  i,q=aq[r['shared_mathematical_family']];r['review_qualifications'].append(ref(ap,'/families/'+str(i)));r['authoritative_application_qualification']=ls(q['theorem_application_guards']);r['current_residual']=q['retained_residual'];r['reviewed_receiver_application']=q['reviewed_receiver_application'];r['explicit_advisory_overrides']=q['explicit_advisory_overrides']
  if pair in ax:
   j,z=ax[pair];r['review_qualifications'].append(ref(axp,'/qualifications/'+str(j)));r['authoritative_application_qualification']+=ls(z['mandatory_qualification'])+ls(z['reviewed_current_guards']);r['additive_source_application']=z['new_source_application'];r['exact_remaining_source_operand']=z['exact_current_remaining_source_operand']
 else:
  i,q=iq[pair];r['review_qualifications'].append(ref(ip,'/binding_qualifications/'+str(i)));r['authoritative_application_qualification']=ls(q['mandatory_qualification']);r['reviewed_receiver_application']=q['new_bounded_statement'];r['current_residual']=q['retained_residual']
 if r['facet_id']in peer:
  i,q=peer[r['facet_id']];r['root_postchange_receiver_application']=q['reviewed_receiver_application'];r['review_qualifications'].append(ref(pp,'/rows/'+str(i)));r['supplemental_receiver_evidence'].append(pin(O+'postchange-peer-applications-v1.md'))
 if pair in closed:
  r.update(status='completed-exact-local-test',whole_local_binding_closed=True,current_residual='The exact finite shared-normalization test is complete. Broader parent/native/complex-branch/algebraic-map questions remain on their other retained facets.',completed_by_record=cl['record_id'],local_completion=pin(O+'local-normalization-completion-v1.json'),root_supplemental_next_action='Reuse the admitted v2 numerical normalizer as an input; replay only for changed dependencies or a new mathematical use.')
 r['authoritative_application_qualification'].append('All original context and broader parent guards remain. Only the separately admitted eight finite-normalization tests are locally completed; no broad parent closes.')
assert len(rows)==2298
coverage=freeze(O+'complete-receiver-coverage-v1.json',dict(root_adjudicated=True,adjudicated_by='root',bindings=len(rows),facets=557,parents=63,source_actions=46,lane_family_counts=cv['counts'],independent_math_families_not_binding_count=True,rows=rows,source_action_reviews=[pin(gp),pin(ap),pin(ip)]+decision['source_action_reviews'],all_literal_source_actions_partial=True,postchange_peer_applications=pin(pp),exact_local_completion=pin(O+'local-normalization-completion-v1.json'),successor_operative_bindings=2290,successor_operative_facets=556,automatic_promotions=0))
inv=read(D+'continuity-prep/generated/operative-inventory-v1.json')['incidences'];op={(r['commitment_id'],r['facet_id'])for r in inv if r['operative_assignment_required']};assert {(r['commitment_id'],r['facet_id'])for r in rows}==op
still=op-closed;targets={}
for r in rs:
 bs=[dict(commitment_id=c,facet_id=f)for c,f in sorted(still)if c in r['parents']and f in r['watched_facets']];assert bs,r['id'];used={b['commitment_id']for b in bs}
 gs=[dict(commitment_id=c,question_guard=r['remaining_operand'],reason='Broader original adapter remains open on its original parent; completed numerical facet is not re-opened.')for c in r['parents']if c not in used]
 targets[r['id']]=dict(candidate_parents=r['parents'],existing_bindings=bs,cross_line_guard_bindings=[],parent_question_guards=gs,completed_subtests=[r['statement']],literal_remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'],remaining_operands=[dict(existing_bindings=bs,remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'])],disposition='enrich-existing-open-residuals-with-completed-clause-annotations',qualifications=r['guards'],new_pending_records=[],whole_facet_closure_inferred=False,full_parent_closed=False,automatic_promotions=0)
res=freeze(O+'root-residual-decisions-v1.json',dict(schema='RootReceiverResidualDecisions-v1',root_adjudicated=True,adjudicated_by='root',selected=selected,residual_targets=targets,new_whole_binding_closures=8,exact_local_completion=pin(O+'local-normalization-completion-v1.json'),automatic_promotions=0))
freeze(O+'residual-handoff-v1.json',dict(all_original_parents_pending=True,automatic_promotions=0,literal_residual_reuse_not_question_omission=True,standalone_pending=[],completed_local_binding_decision=pin(O+'local-normalization-completion-v1.json'),rows=[dict(scoped_record=i,root_residual_decision=res,root_manual_disposition=True,**v)for i,v in targets.items()]))
oldpath=predecessor_input_path('local_debt_lifecycle');old=read(oldpath)
clauses=[dict(record_id=i,existing_bindings=v['existing_bindings'],completed=v['completed_subtests'],remaining=v['literal_remaining_operand'],whole_binding_closed=False)for i,v in targets.items()]
completed=copy.deepcopy(old['completed_bindings'])
for b in cl['completed_bindings']:
 completed.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],status='completed-local-input',completed_by_record=cl['record_id'],completion_test=cl['completion_test'],guards=cl['original_guards'],evidence=cl['evidence'],root_completion=pin(O+'local-normalization-completion-v1.json'),original_binding_ref=b['opening_binding_ref'],whole_parent_closed=False,replay_only_for_changed_dependency_or_new_proof_need=True,automatic_promotions=0))
assert len(completed)==94
freeze(O+'local-debt-lifecycle-v1.json',dict(schema='BindingLocalDebtLifecycle-v1',adjudicated_by='root',current_campaign='Theory386',parent_lifecycle=pin(oldpath),completed_bindings=completed,partial_completed_clauses=old['partial_completed_clauses']+clauses,partial_transitions=old['partial_transitions']+[res],inherited_qualification_transitions=old.get('qualification_transitions',[]),new_exact_local_discharges=8,current_precise_facet_discharges={cl['facet_id']:pin(O+'local-normalization-completion-v1.json')},new_completed_scoped_clauses=len(rs),root_mathematical_adjudication=math,all_broad_original_parents_pending=True,operative_exclusions_are_exact_completed_bindings=True,preserve_all_historical_contexts=True,automatic_promotions=0))
freeze(O+'local-discharge-relations-v1.json',dict(rows=[dict(source=cl['record_id'],target=b['facet_id'],commitment_id=b['commitment_id'],evidence=pin(O+'local-normalization-completion-v1.json'))for b in cl['completed_bindings']],automatic_promotions=0))
print(json.dumps(dict(status='ROOT-MATHEMATICS-FROZEN',records=len(rs),bindings=len(rows),source_actions=46,new_whole_local_closures=8)))
