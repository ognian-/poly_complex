"""Additive current-view correction from explicit root v4; historical prose preserved."""
from common_v1 import *
import copy,collections
oldp='campaign-code/theory396/root/selected-records-input-v3.json';cp='campaign-code/theory396/root/selected-records-input-v4.json';oldpin=pin(oldp);cpin=pin(cp);C=read(cp)['records'];byid={c['id']:c for c in C}
A=read('campaign-code/theory396/admission-review/required-corrections-v1.json');authority=pin('campaign-code/theory396/root/current-guard-adjudication-v1.md');audit=pin('campaign-code/theory396/admission-review/required-corrections-v1.json')
oldpacket=read(OUT/'advisory-packet-v1.json');oldcov=oldpacket['complete_binding_supplement'];oldprobe=oldpacket['current_binding_probes'];oldparent=oldpacket['current_parent_passes'];oldsource=oldpacket['source_action_addenda'];oldsup=oldpacket['successor_test_portfolio']
paths={}
def current(v):
 if isinstance(v,list):return [current(x)for x in v]
 if isinstance(v,dict):
  if v.get('path')==oldp and {'bytes','sha256'}<=v.keys():return dict(v,**cpin)
  if v.get('path')in paths and {'bytes','sha256'}<=v.keys():return dict(v,**paths[v['path']])
  return {k:(x if k.startswith('historical_') or k in ['previous_advisory','previous_revision','original_literal_record','original_source_ref']else current(x))for k,x in v.items()}
 return v
def put(stem,version,obj,old=None,gz=False):
 p=save(stem+'-v'+str(version)+('.json.gz'if gz else'.json'),obj)
 if old:paths[old['path']]=p
 return p
def selected_ref(n,field=''):
 return ptr(cp,'/records/'+str(n-1)+('/'+field if field else''))
def qualified(ns):
 ns=sorted(set(ns));assert all(1<=n<=74 for n in ns)
 if not ns:
  return dict(association='Primary owner has no mathematical-test association for this source-policy facet; no association is invented.',matched_primary_producer_test_ordinals=[],current_changed_producers=[],current_source_policy_argument='The actual21-episode deterministic trajectory evaluation uses12 of21 allocated checker calls per policy, with6 validated,3 useful partial,3 hostile rejected and9 bounded no-path or masked abstentions. Only one exact-schema action is eligible per case, so this supplies typed dispatch/guard evidence, not ranking superiority. The current search diagnosis separately retains phase-ranking regression and generic Unicode controls.',current_policy_inputs=[pin('campaign-code/theory396/trajectory-policy/advisory-packet-v1.json'),pin('campaign-code/theory396/search-diagnosis/seal-v2.json')],remaining_operand='Independently admit multiple exact producers for the same typed output and compare actual routes under equal checker budgets and whole-family holdouts; preserve the original facet-specific receiver/action/budget predicate.',next_exact_test=read('campaign-code/theory396/trajectory-policy/advisory-packet-v1.json')['successor_question'],root_current_guard_authority=authority,original_literal_completion_preserved=True,original_receiver_execution_claimed=False,whole_binding_closed=False,automatic_promotions=0)
 return dict(association='Exact producer-test association supplied by the primary owner; association is not automatic receiver execution.',matched_primary_producer_test_ordinals=ns,current_changed_producers=[dict(ordinal=n,current_selected_record=selected_ref(n),actual_receiver=C[n-1]['actual_receiver'],current_statement=C[n-1]['statement'],current_guard_ref=selected_ref(n,'guards'),remaining_operand=C[n-1]['remaining_operand'],next_exact_test=C[n-1]['next_exact_test'])for n in ns],local_qualifications=(["The fifth-residue exclusion is confined to the800 certified boxes; other positive three-scale branches remain open."]if 13 in ns else[])+(["The log-CY obstruction concerns smooth projective divisorial/SNC compactifications. U itself has trivial canonical bundle and a codimension-two compactification in A. Translation-invariant homology index3Z4 is distinct from the saturated invariant cohomology lattice."]if set(ns)&{7,22}else[])+(["The integral rank16 K3 Betti complement and its independent compact-pair/Seifert review are supplied; signature(2,14) forbids calling the whole complement algebraic. Original period/KS marking and gluing remain."]if set(ns)&{23,29}else[]),root_current_guard_authority=authority,original_literal_completion_preserved=True,original_receiver_execution_claimed=False,whole_binding_closed=False,automatic_promotions=0)
# Explicit association lookup, never inferred from text similarity.
owner={}
profile_cache={}
for lane,p in [('analytic','campaign-code/theory396/analytic/binding-local-followups-v1.json'),('geometry','campaign-code/theory396/geometry/binding-followups-v1.json'),('integral-history','campaign-code/theory396/integral-history/complete-binding-handoff-v1.json.gz')]:
 for j,r in enumerate(read(p)['rows']):
  if lane=='analytic':ns=r['producer_guard_pass']['new_test_ordinals']
  elif lane=='geometry':ns=[z['ordinal']for z in r['changed_receiver_followups']]
  else:
   f=r['current_changed_facet_pass'];fp=f['manifest']['path']
   if fp not in profile_cache:profile_cache[fp]=read(f['manifest'])
   p0=profile_cache[fp];path=f['json_pointer'].split('/')[1:];obj=p0
   for k in path:obj=obj[int(k)]if isinstance(obj,list)else obj[k]
   ns=[n for a in obj['new_producer_assessments']for n in a['producer_tests']]
  owner[r['binding_index']]=(ns,ptr(p,'/rows/'+str(j)))
assert set(owner)==set(range(2290))
P=current(read(oldparent));P['current_guard_correction']=authority;pp=put('parent-substantive-passes',4,P,oldparent)
D=current(read(oldpacket['current_donor_decisions']))
for d,c in zip(D['records'],C):d.update(actual_scoped_statement=c['statement'],actual_receiver=c['actual_receiver'],exact_donor_guards=c['guards'],manual_receiver_boundary=c['remaining_operand'],precise_next_probe=c['next_exact_test'],root_qualified_record=selected_ref(c['ordinal']))
D['current_guard_correction']=authority;dp=put('reviewed-donor-guard-decisions',3,D,oldpacket['current_donor_decisions'])
oldfb=pin(OUT/'post-discovery-question-feedback-v1.json');fb=current(read(oldfb));fb.update(current_selected=cpin,fresh_parent_arguments=pp,current_guard_correction=authority);fbp=put('post-discovery-question-feedback',3,fb,oldfb)
R=current(read(oldprobe));oldR=read(oldprobe)
for i,r in enumerate(R['rows']):
 ns,oref=owner[i];r['historical_unqualified_primary_argument']=ptr(oldprobe['path'],'/rows/'+str(i)+'/receiver_local_primary_argument');r['receiver_local_primary_argument']=qualified(ns)
 for c in r['current_output_candidates']:
  n=c['ordinal'];c.update(root_record=selected_ref(n),donor_receiver=C[n-1]['actual_receiver'],changed_output=C[n-1]['statement'],unresolved_donor_interface=C[n-1]['remaining_operand'],current_guard_ref=selected_ref(n,'guards'))
 r['current_root_qualification_refs'].append(authority)
rp=put('producer-probe-results',4,R,oldprobe,gz=True)
B=current(read(oldcov));oldB=read(oldcov)
for i,r in enumerate(B['rows']):
 ns,oref=owner[i];r['historical_unqualified_primary_argument']=ptr(oldcov['path'],'/rows/'+str(i)+'/receiver_local_primary_argument');r['receiver_local_primary_argument']=qualified(ns);r['current_primary_qualification_refs'].append(authority)
 r['prospective_bounded_probe']=ptr(rp['path'],'/rows/'+str(i))
 res=r['current_residual'];res['historical_unqualified_primary_remaining']=ptr(oldcov['path'],'/rows/'+str(i)+'/current_residual/current_primary_remaining');res['current_primary_remaining']=[dict(ordinal=n,root_record=selected_ref(n),remaining_operand=C[n-1]['remaining_operand'],next_exact_test=C[n-1]['next_exact_test'])for n in sorted(set(ns))] or [dict(source_policy_remaining=qualified(ns)['remaining_operand'],next_exact_test=qualified(ns)['next_exact_test'])];res['current_qualification_refs'].append(authority)
 for key in ['current_scoped_remaining_operands']:
  for d in res[key]:d['remaining_operand']=byid[d['record_id']]['remaining_operand']
 for d in r['current_precise_scoped_residuals']:d['remaining_operand']=byid[d['record_id']]['remaining_operand']
B['current_guard_correction']=authority;B['historical_primary_copies_are_not_current_authority']=True;bp=put('complete-binding-supplement',4,B,oldcov,gz=True)
# Rebuild exact source current views. Literal source arrays and old20 supplements
# remain historical immutable inputs; current addenda carry the operative math.
oldSA=read(oldsource);SA=current(copy.deepcopy(oldSA))
for i,row in enumerate(SA['rows']):
 ns=[c['ordinal']for c in C if i in c['source_action_ordinals']]
 assert ns,(i,'no exact source-associated record')
 row['historical_unqualified_current_applications']=ptr(oldsource['path'],'/rows/'+str(i)+'/current_changed_applications')
 row['current_changed_applications']=[dict(lane='root-qualified-source-consumer',actual_receiver_pass=qualified(ns),current_source_test_ordinals=ns,original_primary_source_reviews=[a['full_review']for a in oldSA['rows'][i]['current_changed_applications']],source_guard='Apply only each current selected receiver and guard; all original source hypotheses remain in the immutable literal record.',next_source_application=[C[n-1]['next_exact_test']for n in ns],remaining_operands=[C[n-1]['remaining_operand']for n in ns],operative_current_qualification_refs=[authority],new_independent_execution_credit=0)]
 row['current_source_next_actions']=[C[n-1]['next_exact_test']for n in ns]
 if i==23:
  row['current_changed_applications'].append(copy.deepcopy(oldSA['rows'][i]['current_changed_applications'][-1]))
for j,row in enumerate(SA['supplemental_source_actions']):
 original=oldSA['supplemental_source_actions'][j];z=original.get('full_current_source_mechanism',original)
 ns=next((z[k]for k in ['test_ordinals','associated_tests','current_tests','associated_test_ordinals']if k in z),None)
 if ns is None:
  inherited=z.get('original_current_source_record',z.get('full_inherited_source_followup',{}));ns=inherited.get('candidate_successor_test_ordinals')
 assert ns,(j,z.keys())
 keep={k:row[k]for k in ['id','original_source_ref','new_source_proposal']if k in row}
 row.clear();row.update(keep,historical_unqualified_current_application=ptr(oldsource['path'],'/supplemental_source_actions/'+str(j)),current_application=qualified(ns),test_ordinals=sorted(set(ns)),missing_producer=[C[n-1]['remaining_operand']for n in ns],next_exact_tests=[C[n-1]['next_exact_test']for n in ns],source_closed=False,automatic_promotions=0)
SA['dpp_existing_source_consumer']=dict(id='conditional-dpp-2609.20556',tests=[72,60,66],current_completed_input=qualified([72]),next_exact_test=C[71]['next_exact_test'],historical_source_surprise=pin('campaign-code/theory396/source-surprise/advisory-packet-v1.json'))
SA['current_guard_correction']=authority;sap=put('source-action-addenda',4,SA,oldsource)
SF=copy.deepcopy(read(oldpacket['source_followups']));SF['current_source_addenda']=sap;SF['current_guard_correction']=authority;SF['original_literal_and_prefix_arrays_are_historical_inputs']=True
for src in SF['additional_source_followups'][20:]:
 if src['id']=='oai-conditional-coordinate-memory-2026-09-26':src['historical_previous_next_source_application']=src['next_source_application'];src['next_source_application']='Consume the completed classifier annotation and exact memory mode in an actual original geometric/recorder domain, with separately constructed source noise, centering and independence inputs. '+C[73]['next_exact_test']
sfp=put('source-followups',4,SF,oldpacket['source_followups'])
IC=current(read(oldpacket['inherited_discovery_complete_consumers']))
for i,r in enumerate(IC['rows']):
 c=C[r['consumer_test_ordinal']-1];r['historical_previous_current_fields']=ptr(oldpacket['inherited_discovery_complete_consumers']['path'],'/rows/'+str(i));r.update(current_selected_receiver=selected_ref(c['ordinal']),actual_current_result=c['statement'],actual_receiver=c['actual_receiver'],remaining_consumer_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],receiver_specific_guards=c['guards'],current_guard_adjudication=authority)
icp=put('inherited-discovery-consumer-results',2,IC,oldpacket['inherited_discovery_complete_consumers'])
ND=current(read(oldpacket['new_discovery_handoff']))
fixes={r['id']:r for r in A['discovery_action_corrections']}
for i,d in enumerate(ND['questions']):
 if d['id']in fixes:
  f=fixes[d['id']];d['historical_previous_next_exact_test']=d['next_exact_test'];d['current_completed_inputs']=f['current_completed_inputs'];d['next_exact_test']=f['next_action']
 d['current_qualified_consumer_operands']=[dict(test_ordinal=n,current_result=selected_ref(n),remaining_operand=C[n-1]['remaining_operand'],next_exact_test=C[n-1]['next_exact_test'],current_guard_ref=selected_ref(n,'guards'))for n in d['tests']]
 d['current_guard_adjudication']=authority
ndp=put('new-discovery-handoff',4,ND,oldpacket['new_discovery_handoff'])
T=current(read(oldsup))
for i,(t,c)in enumerate(zip(T['tests'],C)):
 t['historical_previous_current_guard_view']=ptr(oldsup['path'],'/tests/'+str(i));t.update(current_scoped_input_ref=selected_ref(c['ordinal']),current_exact_residuals=[c['remaining_operand']],next_exact_test=c['next_exact_test'],actual_receiver=c['actual_receiver'],current_qualified_guards=c['guards'],reopening_conditions=[c['remaining_operand']],current_guard_adjudication=authority)
 t['missing_registered_producer']['exact_required_input']=c['remaining_operand']
 t['additional_discovery_questions']=[dict(id=d['id'],question=ptr(ndp['path'],'/questions/'+str(j)),next_exact_test=d['next_exact_test'])for j,d in enumerate(ND['questions'])if c['ordinal']in d['tests']]
 t['inherited_discovery_consumer_followups']=[dict(discovery_id=r['discovery_id'],current_comparison=ptr(icp['path'],'/rows/'+str(j)),next_exact_test=r['next_exact_test'])for j,r in enumerate(IC['rows'])if r['consumer_test_ordinal']==c['ordinal']]
 t['required_current_qualification_refs'].append(authority)
T.update(source_followups=sfp,complete_binding_handoff=bp,new_discovery_handoff=ndp,inherited_discovery_complete_consumer_review=icp,current_guard_adjudication=authority);tp=put('successor-test-portfolio',6,T,oldsup)
RES=current(read(oldpacket['residual_decisions']))
for rid,r in RES['residual_targets'].items():
 c=byid[rid];r.update(completed_subtests=[c['statement']],remaining_operand=c['remaining_operand'],next_action=c['next_exact_test'],qualifications=c['guards'],root_qualified_donor_ref=selected_ref(c['ordinal']))
 for q in r['parent_question_guards']:q['guard']=c['remaining_operand']
res=put('residual-decisions-advisory',3,RES,oldpacket['residual_decisions'])
H=current(read(oldpacket['residual_handoff']));H['root_residual_decision']=res;H['rows']=[dict(record_id=rid,**r)for rid,r in RES['residual_targets'].items()];hp=put('residual-handoff-advisory',3,H,oldpacket['residual_handoff'])
L=current(read(oldpacket['local_debt_lifecycle']))
for i,(r,c)in enumerate(zip(L['new_completed_scoped_clauses'],C)):r.update(completed=c['statement'],remaining=c['remaining_operand'],root_qualified_record=selected_ref(c['ordinal']))
L['current_guard_adjudication']=authority;lp=put('local-debt-lifecycle-advisory',4,L,oldpacket['local_debt_lifecycle'])
PR=current(read(oldpacket['successor_preservation']));PR.update(binding_supplement=bp,parent_passes=pp,successor_portfolio=tp,precise_residual_decisions=res,source_followups=sfp,new_discovery_handoff=ndp,inherited_discovery_complete_consumer_review=icp,current_guard_adjudication=authority);prp=put('successor-preservation',6,PR,oldpacket['successor_preservation'])
roles=dict(post_discovery_feedback=fbp,complete_binding_supplement=bp,current_binding_probes=rp,current_parent_passes=pp,current_donor_decisions=dp,residual_decisions=res,residual_handoff=hp,local_debt_lifecycle=lp,successor_test_portfolio=tp,source_followups=sfp,source_action_addenda=sap,successor_preservation=prp,new_discovery_handoff=ndp,inherited_discovery_complete_consumers=icp)
pretty=len((json.dumps(B,indent=2,ensure_ascii=False)+'\n').encode());assert pretty<100000000,pretty
save('current-view-revision-map-v1.json',dict(schema='Theory396CurrentViewRevisionMap-v1',root_selected=cpin,previous_advisory=pin(OUT/'advisory-packet-v1.json'),current_roles=roles,current_guard_adjudication=authority,correction_inventory=audit,all_original_primary_copies_historical=True,primary_associations=dict(analytic='producer_guard_pass.new_test_ordinals',geometry='changed_receiver_followups.ordinal',integral_history='facet.new_producer_assessments.producer_tests'),exact_counts_preserved=True,projected_pretty_coverage_bytes=pretty,automatic_promotions=0))
print('Current views regenerated from qualified root v4; root coverage bytes',pretty)
