"""Apply root's explicit mathematical decisions after all independent packets are sealed."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory385/';O=D+'root/'
sys.path.insert(0,str(R/D/'publication-prep'))
from campaign_context_v1 import predecessor_input_path
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def ref(p,ptr=''):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def freeze(p,x):
 b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def aslist(x):return [x] if isinstance(x,str) else x

decision=read(O+'scoped-math-admission-v1.json')
assert decision['root_adjudicated'] and decision['automatic_promotions']==0
reviews={
 'geometry':[D+'review-geometry/review-v1.json',D+'review-geometry/review.md'],
 'analytic':[D+'review-analytic/review-v1.json',D+'review-analytic/fullreview-v1.md'],
 'integral-history':[D+'review-integral/review-v1.json',D+'review-integral/reconstruction-v1.md'],
 'root':[D+'review-prismatic/review-v1.json',D+'review-prismatic/fullmathreview.md'],
}
for k in ['geometry','integral','analytic','prismatic']:
 p=D+'review-'+k+('/review-seal-v1.json' if k=='integral' else '/seal-v1.json')
 assert (R/p).is_file(),p
math=pin(O+'mathematical-adjudication-v1.md')
rs=copy.deepcopy(read(O+'selected-records-draft-v1.json')['records'])
assert len(rs)==37 and {r['id'] for r in rs}==set(decision['record_decisions'])
for r in rs:
 q=decision['record_decisions'][r['id']]
 assert q['decision']=='admit-scoped-with-guards' and q['automatic_promotions']==0
 if 'parents' in q or 'watched_facets' in q:
  r['historical_candidate_targets']=dict(parents=r['parents'],watched_facets=r['watched_facets'])
  r['parents']=q.get('parents',r['parents'])
  r['watched_facets']=q.get('watched_facets',r['watched_facets'])
 r.update(statement=q.get('statement',r['statement']),remaining_operand=q.get('remaining_operand',r['remaining_operand']),
  authority_class=q['authority'],authority=q['authority'],root_adjudicated=True,root_adjudication_required=False,
  adjudicated_by='root',status='accepted-scoped-with-guards',callable_services=q['callable_services'],
  root_mathematical_adjudication=math,
  authority_boundary='Only this receiver-local clause is admitted. No broader parent completion, native input, source-law provenance or automatic composition follows.')
 if 'reviewed_current_guards' in q:
  r['historical_candidate_guards']=copy.deepcopy(r['guards'])
  r['guard_supersession']=q['guard_supersession']
  r['guards']=copy.deepcopy(q['reviewed_current_guards'])
 r['guards'] += q['qualifications']
 r['evidence'] += [pin(p) for p in reviews[r['integration_lane']]]+q.get('supplemental_evidence',[])
 r.setdefault('source_anchors',[]).extend(q.get('supplemental_source_anchors',[]))
 r['source_action_results']=q.get('source_action_results',[]); r.pop('proposed_callable_services',None);r.setdefault('title',r['id'][5:].replace('-',' '))
selected=freeze(O+'selected-records-input-v1.json',dict(root_adjudicated=True,records=rs,automatic_promotions=0))
freeze(O+'reviewed-mathematics-freeze-v1.json',dict(root_adjudicated=True,selected=selected,
 root_decision=pin(O+'scoped-math-admission-v1.json'),reviews=[pin(p) for rr in reviews.values() for p in rr],
 lane_advisories=[pin(D+p) for p in ['geometry/complete-seal-v2.json','integral-history/primary-seal-v1.json',
 'analytic/complete-seal-v1.json','root/prismatic/complete-candidate-seal-v1.json']],
 selective_formalization='No new Lean kernel claimed; inherited kernels retain their exact original scope.',runtime_validation_required_for_public_activation=True,automatic_promotions=0))

cv=read(D+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz');rows=cv['rows']
gp=D+'review-geometry/coverage-family-review-v1.json'
gqs={j:(i,q) for i,q in enumerate(read(gp)['families']) for j in q['binding_ordinals']}
ap=D+'review-analytic/coverage-family-qualifications-v1.json'
aqs={q['family_id']:(i,q) for i,q in enumerate(read(ap)['families'])}
ip=decision['integral_coverage_review']['path']
iqdoc=read(ip);iqs={(q['commitment_id'],q['facet_id']):(i,q) for i,q in enumerate(iqdoc['binding_qualifications'])}
supp=decision['coverage_overrides']
for r in rows:
 r['primary_advisory_application']=r.pop('actual_receiver_application')
 r['primary_advisory_remaining_operand']=copy.deepcopy(r['current_residual'])
 r.update(root_adjudicated=True,adjudicated_by='root',status='substantive-bounded-receiver-pass-with-retained-residual',independent_experiment_per_binding=False)
 lane=r['lane'];r['review_qualifications'].append(ref(reviews[lane][0]))
 if lane=='geometry':
  j=int(r['primary_binding_pass']['json_pointer'].rsplit('/',1)[1]);i,q=gqs[j]
  r['review_qualifications'].append(ref(gp,'/families/'+str(i)))
  r['authoritative_application_qualification']=[q['qualification']]
  r['current_residual']=q['remaining_operand']
 elif lane=='analytic':
  i,q=aqs[r['shared_mathematical_family']]
  r['review_qualifications'].append(ref(ap,'/families/'+str(i)))
  r['authoritative_application_qualification']=q['theorem_application_guards']
  r['current_residual']=q['retained_residual'];r['reviewed_receiver_application']=q['reviewed_receiver_application']
  r['explicit_advisory_overrides']=q['explicit_advisory_overrides']
 else:
  i,q=iqs[r['commitment_id'],r['facet_id']]
  r['review_qualifications'].append(ref(ip,'/binding_qualifications/'+str(i)))
  r['authoritative_application_qualification']=aslist(q['mandatory_qualification'])
  r['reviewed_receiver_application']=q.get('reviewed_receiver_application',q['mandatory_qualification'])
  r['current_residual']=q['retained_residual']
 for x in supp:
  match=(lane in x.get('lanes',[lane]) and
   (not x.get('family_ids') or r['shared_mathematical_family'] in x['family_ids']) and
   (not x.get('facet_ids') or r['facet_id'] in x['facet_ids']) and
   (not x.get('binding_pairs') or [r['commitment_id'],r['facet_id']] in x['binding_pairs']))
  if not match:continue
  if x.get('additive_only'):assert not any(k in x for k in ['remaining_operand','next_action','reviewed_receiver_application'])
  r['authoritative_application_qualification'] += x['qualifications']
  r['supplemental_receiver_evidence'] += x['evidence']
  if x.get('reviewed_receiver_application'):r['root_postchange_receiver_application']=x['reviewed_receiver_application']
  if x.get('remaining_operand'):r['current_residual']=x['remaining_operand']
  if x.get('next_action'):r['root_supplemental_next_action']=x['next_action']
 r['authoritative_application_qualification'].append('Every original literal completion test and historical guard remains operative; this family application does not close its broader parent.')
assert len(rows)==2298
coverage=freeze(O+'complete-receiver-coverage-v1.json',dict(root_adjudicated=True,adjudicated_by='root',
 bindings=len(rows),facets=557,parents=63,source_actions=46,lane_family_counts=cv['counts'],
 independent_math_families_not_binding_count=True,rows=rows,
 source_action_reviews=[pin(gp),pin(ap),pin(ip)]+decision['source_action_reviews'],
 all_literal_source_actions_partial=True,automatic_promotions=0))

inv=read(D+'continuity-prep/generated/operative-inventory-v1.json')['incidences']
op={(r['commitment_id'],r['facet_id']) for r in inv if r['operative_assignment_required']}
assert {(r['commitment_id'],r['facet_id']) for r in rows}==op
targets={}
for r in rs:
 bs=[dict(commitment_id=c,facet_id=f) for c,f in sorted(op) if c in r['parents'] and f in r['watched_facets']]
 assert bs,r['id'];used={b['commitment_id'] for b in bs}
 gs=[dict(commitment_id=c,question_guard=r['remaining_operand'],reason='Broader original adapter remains open without fabricating a duplicate narrow facet.') for c in r['parents'] if c not in used]
 targets[r['id']]=dict(candidate_parents=r['parents'],existing_bindings=bs,cross_line_guard_bindings=[],parent_question_guards=gs,
  completed_subtests=[r['statement']],literal_remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'],
  remaining_operands=[dict(existing_bindings=bs,remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'])],
  disposition='enrich-existing-residuals-with-completed-clause-annotations',qualifications=r['guards'],new_pending_records=[],
  whole_facet_closure_inferred=False,full_parent_closed=False,automatic_promotions=0)
res=freeze(O+'root-residual-decisions-v1.json',dict(schema='RootReceiverResidualDecisions-v1',root_adjudicated=True,
 adjudicated_by='root',selected=selected,residual_targets=targets,new_whole_binding_closures=0,automatic_promotions=0))
freeze(O+'residual-handoff-v1.json',dict(all_original_parents_pending=True,automatic_promotions=0,
 literal_residual_reuse_not_question_omission=True,standalone_pending=[],rows=[dict(scoped_record=i,root_residual_decision=res,root_manual_disposition=True,**v) for i,v in targets.items()]))
oldpath=predecessor_input_path('local_debt_lifecycle');old=read(oldpath)
clauses=[dict(record_id=i,existing_bindings=v['existing_bindings'],completed=v['completed_subtests'],remaining=v['literal_remaining_operand'],whole_binding_closed=False) for i,v in targets.items()]
freeze(O+'local-debt-lifecycle-v1.json',dict(schema='BindingLocalDebtLifecycle-v1',adjudicated_by='root',current_campaign='Theory385',
 parent_lifecycle=pin(oldpath),completed_bindings=old['completed_bindings'],partial_completed_clauses=old['partial_completed_clauses']+clauses,
 partial_transitions=old['partial_transitions']+[res],inherited_qualification_transitions=old.get('qualification_transitions',[]),
 new_exact_local_discharges=0,current_precise_facet_discharges={},new_completed_scoped_clauses=len(rs),root_mathematical_adjudication=math,
 all_broad_original_parents_pending=True,operative_exclusions_are_exact_completed_bindings=True,preserve_all_historical_contexts=True,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-MATHEMATICS-FROZEN',records=len(rs),bindings=len(rows),source_actions=46,new_whole_closures=0)))
